#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Умный краулер документации docs.vsellm.ru: автоматически обходит все страницы
из бокового меню и конвертирует их в чистый Markdown для RAG.
"""

import os
import re
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin, urlparse
from playwright.sync_api import sync_playwright

BASE_URL = "https://docs.vsellm.ru/"
OUTPUT_DIR = Path('wiki')
HEADLESS = True

EXTRACT_DOC_FULL_JS = r"""
() => {
    // Убираем навигацию, шапки, темы
    const noise = document.querySelectorAll('nav, header, footer, script, style, noscript, iframe, svg, form');
    noise.forEach(el => el.remove());

    const title = document.querySelector('h1')?.innerText?.trim() || document.title;
    const metaDesc = document.querySelector('meta[name="description"]')?.content || '';
    
    // Основной контент статьи
    const main = document.querySelector('main') || document.body;

    function convertNodeToMd(node) {
        if (node.nodeType === 3) {
            return node.nodeValue.replace(/\s+/g, ' ');
        }
        if (node.nodeType !== 1) return '';

        const tag = node.tagName.toLowerCase();
        let md = '';

        if (/^h[1-6]$/.test(tag)) {
            const level = Math.min(parseInt(tag[1], 10), 4);
            return `\n\n${'#' * level} ${node.innerText.trim()}\n\n`;
        }

        if (tag === 'p') {
            return `\n\n${node.innerText.trim()}\n\n`;
        }

        if (tag === 'pre') {
            const code = node.innerText.trim();
            return `\n\n\`\`\`python\n${code}\n\`\`\`\n\n`;
        }

        if (tag === 'ul' || tag === 'ol') {
            let listMd = '\n';
            for (const li of node.querySelectorAll('li')) {
                listMd += `* ${li.innerText.trim()}\n`;
            }
            return listMd + '\n';
        }

        // Блоки шагов (например, Быстрый старт)
        if (node.classList && node.classList.contains('docs-steps')) {
            let stepsMd = '\n';
            const steps = node.querySelectorAll('.docs-step');
            steps.forEach(step => {
                const num = step.querySelector('.docs-step-number')?.innerText?.trim() || '';
                const title = step.querySelector('.docs-step-title')?.innerText?.trim() || '';
                const desc = step.querySelector('.docs-step-desc')?.innerText?.trim() || '';
                stepsMd += `### Шаг ${num}: ${title}\n${desc}\n\n`;
            });
            return stepsMd;
        }

        // Рекурсивный обход детей
        for (const child of node.childNodes) {
            md += convertNodeToMd(child);
        }
        return md;
    }

    return {
        title: title,
        description: metaDesc,
        content: convertNodeToMd(main)
    };
}
"""

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"🕷️ Запуск краулера документации с {BASE_URL}...")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        page = browser.new_page()

        print(f"📥 Загрузка главной страницы меню: {BASE_URL}")
        page.goto(BASE_URL, wait_until='domcontentloaded', timeout=30000)
        page.wait_for_timeout(1000)

        # Собираем все уникальные ссылки из навигационного меню
        links = page.eval_on_selector_all('nav a[href], .docs-shell a[href]', 'els => els.map(e => e.href)')
        
        doc_urls = set()
        for link in links:
            parsed_link = urljoin(BASE_URL, link)
            if parsed_link.startswith("https://docs.vsellm.ru"):
                # Убираем якоря и хвостики
                clean_url = parsed_link.split('#')[0].rstrip('/') + '/'
                doc_urls.add(clean_url)

        # Добавим корень принудительно
        doc_urls.add(BASE_URL)
        
        sorted_urls = sorted(list(doc_urls))
        print(f"📋 Найдено уникальных страниц документации: {len(sorted_urls)}")
        for u in sorted_urls:
            print(f"   - {u}")

        print("\n🚀 Начинаем выкачку контента...")
        for idx, url in enumerate(sorted_urls, 1):
            print(f"[{idx}/{len(sorted_urls)}] Парсинг: {url}")
            try:
                page.goto(url, wait_until='domcontentloaded', timeout=25000)
                page.wait_for_timeout(800)

                data = page.evaluate(EXTRACT_DOC_FULL_JS)
                title = data.get('title', 'Документация VseLLM')
                desc = data.get('description', 'Официальная документация платформы VseLLM.')
                raw_content = data.get('content', '')

                # Формируем имя файла на основе пути
                parsed_path = urlparse(url).path.strip('/')
                if not parsed_path:
                    slug = "fast-start"
                else:
                    slug = parsed_path.replace('/', '-')

                filename = f"docs-{slug}.md"
                doc_id = f"DOCS-{slug.upper().replace('-', '_')}"

                # Сборка Markdown с YAML Frontmatter
                markdown = f"""---
id: "{doc_id}"
title: "{title.replace('"', "'").strip()}"
url: "{url}"
category: "API Reference & Guides"
description: "{desc.replace('"', "'").strip()}"
tags: ["docs", "{slug}", "vsellm"]
updated_at: "{datetime.now().strftime('%Y-%m-%d')}"
---

{raw_content}
"""
                # Чистим пустые строки
                cleaned_md = re.sub(r'\n{3,}', '\n\n', markdown)
                
                file_path = OUTPUT_DIR / filename
                file_path.write_text(cleaned_md, encoding='utf-8')
                print(f"  └─> Сохранено: {filename} [ID: {doc_id}]")

                time.sleep(0.1)

            except Exception as e:
                print(f"  ❌ Ошибка на {url}: {e}")

        browser.close()

    print("\n🎉 Выкачка документации успешно завершена!")
    print("👉 Теперь выполните команды для обновления индекса и базы данных:")
    print("   1. python scripts/build_index.py --fix")
    print("   2. docker compose run --rm indexer")

if __name__ == '__main__':
    main()