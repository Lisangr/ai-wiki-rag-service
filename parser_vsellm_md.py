import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse, urlunparse

from playwright.sync_api import sync_playwright

# --- НАСТРОЙКИ ---
OUTPUT_DIR = Path('wiki')  # Сохраняем сразу в каталог базы знаний
HEADLESS = True
BLOCKED_DOMAINS = (
    'mc.yandex.ru',
    'google-analytics.com',
    'googletagmanager.com',
    'top-fwz1.mail.ru',
    'vk.com',
    'facebook.com',
)

# Исходный пул ссылок из SEO Spider
RAW_URLS = [
    "https://vsellm.ru/models/xiaomi/mimo-v2.5-pro",
    "https://vsellm.ru/models/deepseek/deepseek-v4.1-flash-0423",
    "https://vsellm.ru/models/xiaomi/mimo-v2.6-flash",
    "https://vsellm.ru/models/google/gemini-embedding-2",
    "https://vsellm.ru/models/deepseek/deepseek-v4-flash-0423",
    "https://vsellm.ru/models/openai/text-embedding-3-small",
    "https://vsellm.ru/models/openai/gpt-5",
    "https://vsellm.ru/referral",
    "https://vsellm.ru/models/google/gemini-3.1-flash-lite",
    "https://vsellm.ru/models/bytedance-seed/seedream-5-0-flash",
    "https://vsellm.ru/models/z-ai/glm-5",
    "https://vsellm.ru/models/anthropic/claude-sonnet-5.5",
    "https://vsellm.ru/models/google/gemini-2.5-pro",
    "https://vsellm.ru/models/openai/gpt-4.1",
    "https://vsellm.ru/docs",
    "https://vsellm.ru/models/anthropic/claude-opus-5.5",
    "https://vsellm.ru/status_page",
    "https://vsellm.ru/documents/oferta.pdf",
    "https://vsellm.ru/status/models?hours=72",
    "https://vsellm.ru/models/moonshotai/kimi-k2.6",
    "https://vsellm.ru/models/anthropic/claude-sonnet-5",
    "https://vsellm.ru/models/z-ai/glm-4.6",
    "https://vsellm.ru/models/z-ai/glm-4.7",
    "https://n8n-business.vsellm.ru/",
    "https://vsellm.ru/models/openai/gpt-5.2-codex",
    "https://vsellm.ru/models/openai/gpt-5-nano",
    "https://vsellm.ru/models/z-ai/glm-5.3-flashx",
    "https://vsellm.ru/models/google/gemini-3.8-flash",
    "https://vsellm.ru/models/openai/gpt-5.6-sol",
    "https://vsellm.ru/models/openai/gpt-chat-latest",
    "https://vsellm.ru/models/openai/gpt-image-1",
    "https://vsellm.ru/models/openai/gpt-4.1-mini",
    "https://vsellm.ru/models/qwen/qwen3.8-max",
    "https://vsellm.ru/models/openai/gpt-image-2",
    "https://vsellm.ru/models/meta-llama/llama-3.3-70b-instruct",
    "https://vsellm.ru/models/google/gemini-3.5-flash",
    "https://vsellm.ru/models/qwen/qwen3.5-flash",
    "https://vsellm.ru/models/google/gemini-4-argon",
    "https://vsellm.ru/models/qwen/qwen3-235b-a22b",
    "https://vsellm.ru/models/qwen/qwen3-embedding-4b",
    "https://vsellm.ru/models/typesafe/jev-1.13",
    "https://vsellm.ru/models/typesafe/jev-1.14",
    "https://vsellm.ru/models/moonshotai/kimi-k2.7-code",
    "https://vsellm.ru/models/bytedance-seed/seedream-4.5",
    "https://vsellm.ru/models/minimax/minimax-m3.1-flash",
    "https://vsellm.ru/models/openai/gpt-image-1-mini",
    "https://vsellm.ru/models/qwen/qwen3.6-35b-a3b",
    "https://vsellm.ru/models/google/gemini-3.6-flash",
    "https://vsellm.ru/status/models",
    "https://vsellm.ru/models/openai/gpt-6.1-sol",
    "https://vsellm.ru/models/openai/gpt-6-luna",
    "https://vsellm.ru/models/openai/gpt-5.4-nano",
    "https://vsellm.ru/models/deepseek/deepseek-v3.2",
    "https://vsellm.ru/models/qwen/qwen3.8-27b",
    "https://vsellm.ru/models/deepseek/deepseek-v4.1-flash-1017",
    "https://vsellm.ru/models/openai/gpt-6-astra",
    "https://vsellm.ru/models/z-ai/glm-5.3-prime",
    "https://vsellm.ru/status?days=7",
    "https://vsellm.ru/models/openai/gpt-oss-120b",
    "https://vsellm.ru/models/deepseek/deepseek-v4-pro-0423",
    "https://vsellm.ru/models/openai/gpt-6.1-terra",
    "https://vsellm.ru/models/anthropic/claude-opus-4.6",
    "https://vsellm.ru/models/anthropic/claude-opus-4.5",
    "https://vsellm.ru/models/openai/gpt-image-2.6-sunburst",
    "https://vsellm.ru/models/z-ai/glm-5.3",
    "https://n8n-business.vsellm.ru/?utm_source=vsellm_blog&utm_medium=article&utm_campaign=n8n_guide",
    "https://vsellm.ru/models/deepseek/deepseek-v4-flash",
    "https://vsellm.ru/models/moonshotai/kimi-k3",
    "https://vsellm.ru/models/openai/gpt-5.6-luna",
    "https://vsellm.ru/models/anthropic/claude-opus-4.8",
    "https://vsellm.ru/blog/gaid-po-n8n-kak-bystro-osvoit-platformu",
    "https://vsellm.ru/models/anthropic/claude-opus-4.7",
    "https://vsellm.ru/models/z-ai/glm-5.1",
    "https://vsellm.ru/models/z-ai/glm-5.2",
    "https://vsellm.ru/blog/kak-vsellm-pomogaet-onlain-shkole-vesti-kurs-po-n8n-keis-akademii-internet-marketinga",
    "https://vsellm.ru/status/models?hours=168",
    "https://vsellm.ru/models/qwen/qwen3.7-plus",
    "https://vsellm.ru/models/google/gemini-3.7-flash",
    "https://vsellm.ru/blog/kak-oplatit-n8n-iz-rossii-v-2026-godu",
    "https://vsellm.ru/models/deepseek/deepseek-v4-pro-0813",
    "https://vsellm.ru/models/z-ai/glm-4.7-flash",
    "https://vsellm.ru/models/openai/gpt-4o-mini",
    "https://vsellm.ru/blog/n8n-besplatno-kak-poluchit-i-podklyuchit-k-platforme-neiroseti",
    "https://vsellm.ru/provider/VSELLM",
    "https://vsellm.ru/models/deepseek/deepseek-v4-flash-0731",
    "https://vsellm.ru/models/yandex/gpt-5.1",
    "https://vsellm.ru/models/anthropic/claude-fable-5.2",
    "https://vsellm.ru/models/anthropic/claude-fable-5.1",
    "https://vsellm.ru/status",
    "https://vsellm.ru/status?days=14",
    "https://vsellm.ru/models/xiaomi/mimo-v2.5",
    "https://vsellm.ru/models/qwen/qwen3.5-397b-a17b",
    "https://vsellm.ru/models/deepseek/deepseek-v4-flash-vision-exp",
    "https://vsellm.ru/models/x-ai/grok-imagine-image",
    "https://vsellm.ru/models/openai/gpt-4.1-nano",
    "https://vsellm.ru/models/openai/gpt-oss-20b",
    "https://vsellm.ru/models/moonshotai/kimi-k3.1-pro",
    "https://vsellm.ru/models/moonshotai/kimi-k3.1-pro-highspeed",
    "https://vsellm.ru/models/google/gemini-embedding-001",
    "https://vsellm.ru/models/qwen/qwen3.6-flash",
    "https://n8n-business.vsellm.ru/?utm_source=vsellm_blog&utm_medium=article&utm_campaign=n8n_free",
    "https://vsellm.ru/models/yandex/gpt-5-pro",
    "https://vsellm.ru/models/openai/gpt-image-2.6-flare",
    "https://vsellm.ru/models/openai/text-embedding-3-large",
    "https://vsellm.ru/models/google/gemini-3.1-pro-preview",
    "https://vsellm.ru/",
    "https://vsellm.ru/documents/politika.pdf",
    "https://vsellm.ru/models/qwen/qwen3.8-2.4t-a95b",
    "https://vsellm.ru/status/models?hours=6",
    "https://vsellm.ru/models/minimax/minimax-m3",
    "https://vsellm.ru/models/z-ai/glm-5v-turbo",
    "https://vsellm.ru/models/google/gemini-3.1-pro-preview-customtools",
    "https://vsellm.ru/models/qwen/qwen3.7-max",
    "https://vsellm.ru/models/deepseek/deepseek-v4.1-flash",
    "https://vsellm.ru/models/bytedance-seed/seedream-5-0-pro",
    "https://vsellm.ru/models/openai/gpt-5.3-codex",
    "https://vsellm.ru/models/openai/gpt-6.2-sol",
    "https://vsellm.ru/models/qwen/qwen3.5-plus",
    "https://vsellm.ru/models/anthropic/claude-haiku-5.5",
    "https://vsellm.ru/models/openai/gpt-5.4-pro",
    "https://vsellm.ru/models/qwen/qwen3-embedding-8b",
    "https://vsellm.ru/status/models?hours=24",
    "https://vsellm.ru/status?days=30",
    "https://vsellm.ru/models/openai/gpt-5-mini",
    "https://vsellm.ru/models/openai/gpt-6-sol",
    "https://vsellm.ru/models/google/gemini-3.1-flash-lite-image",
    "https://vsellm.ru/models/xiaomi/mimo-v2.6-pro-ultraspeed",
    "https://vsellm.ru/models/openai/gpt-image-2.5-flare",
    "https://vsellm.ru/models/google/gemini-3.1-flash-image",
    "https://vsellm.ru/models/anthropic/claude-sonnet-4.5",
    "https://vsellm.ru/models/anthropic/claude-sonnet-4.6",
    "https://vsellm.ru/models/google/gemini-nano-banana-2.1",
    "https://vsellm.ru/models/z-ai/glm-5.3-flash",
    "https://vsellm.ru/models/anthropic/claude-fable-5",
    "https://vsellm.ru/models/qwen/qwen3.8-omni-flash",
    "https://vsellm.ru/models/openai/gpt-5.4",
    "https://vsellm.ru/models/openai/gpt-5.2",
    "https://vsellm.ru/models/openai/gpt-5.1",
    "https://vsellm.ru/models/openai/gpt-6.2-astra",
    "https://vsellm.ru/models/x-ai/grok-imagine-image-2.0",
    "https://vsellm.ru/models/openai/gpt-5.5",
    "https://vsellm.ru/models/z-ai/glm-4.5-air",
    "https://vsellm.ru/models/google/gemini-3-pro-image",
    "https://vsellm.ru/models/bytedance-seed/seedream-5-0-lite",
    "https://vsellm.ru/models/z-ai/glm-4.6v",
    "https://vsellm.ru/models/qwen/qwen4-max",
    "https://vsellm.ru/models/google/gemini-2.5-flash-image",
    "https://vsellm.ru/models/deepseek/deepseek-v4-pro",
    "https://vsellm.ru/models/qwen/qwen3.6-plus",
    "https://vsellm.ru/models/qwen/qwen3.8-flash",
    "https://vsellm.ru/models/meta/muse-spark-1.3",
    "https://vsellm.ru/models/google/gemini-2.5-flash",
    "https://vsellm.ru/models/google/gemini-4-carbon",
    "https://vsellm.ru/status/models?hours=12",
    "https://vsellm.ru/models/anthropic/claude-opus-5",
    "https://vsellm.ru/models/openai/gpt-image-2.5-sunburst",
    "https://vsellm.ru/models/google/gemini-3-flash-preview",
    "https://vsellm.ru/models/meta/muse-wonder-1.0",
    "https://vsellm.ru/models/openai/gpt-5.6-terra",
    "https://vsellm.ru/models/anthropic/claude-haiku-4.5",
    "https://vsellm.ru/static/politika.pdf",
    "https://vsellm.ru/models/yandex/aliceai-art-3.0",
    "https://vsellm.ru/models/openai/gpt-5.4-mini",
    "https://vsellm.ru/models/yandex/gpt5.1-pro",
    "https://vsellm.ru/models/openai/gpt-4o",
    "https://vsellm.ru/models/google/gemini-3.5-flash-lite",
    "https://vsellm.ru/models/x-ai/grok-4.6",
    "https://vsellm.ru/models/x-ai/grok-4.7",
    "https://vsellm.ru/blog",
    "https://vsellm.ru/models/xiaomi/mimo-v2.6-pro",
    "https://vsellm.ru/models/qwen/qwen3-235b-a22b-2507",
    "https://vsellm.ru/models/qwen/qwen3.7-flash",
]

# --- JS-СКРИПТ ИЗВЛЕЧЕНИЯ СЕМАНТИЧЕСКИХ ДАННЫХ В БРАУЗЕРЕ ---
EXTRACT_MD_JS = r"""
() => {
    const NOISE_SELECTORS = [
        'nav', 'header', 'footer', '.navbar', '.header', '.footer',
        '.cookie-banner', '.modal', '.popup', '#cookie-consent',
        'script', 'style', 'noscript', 'iframe', 'svg',
        '.breadcrumbs', '.auth-buttons', '.login-btn', '.register-btn'
    ];

    // Удаляем технический шум и рекламу/куки
    for (const sel of NOISE_SELECTORS) {
        document.querySelectorAll(sel).forEach(el => el.remove());
    }

    const metaDesc = document.querySelector('meta[name="description"]')?.content ||
                     document.querySelector('meta[property="og:description"]')?.content || '';
    const h1Text = document.querySelector('h1')?.innerText?.replace(/\s+/g, ' ')?.trim() || '';
    const pageTitle = document.title?.replace(/\s+/g, ' ')?.trim() || '';

    // Определяем основной корневой контейнер
    const root = document.querySelector('main') || 
                 document.querySelector('article') || 
                 document.querySelector('#__next') || 
                 document.body;

    function isVisible(el) {
        if (!el || el.nodeType !== 1) return false;
        const style = window.getComputedStyle(el);
        return style.display !== 'none' && style.visibility !== 'hidden' && parseFloat(style.opacity) > 0;
    }

    function parseTable(tableEl) {
        const rows = [];
        for (const tr of tableEl.querySelectorAll('tr')) {
            if (!isVisible(tr)) continue;
            const cells = [];
            for (const cell of tr.querySelectorAll('th, td')) {
                cells.push(cell.innerText.replace(/[\r\n\t]+/g, ' ').trim());
            }
            if (cells.length > 0) rows.push(cells);
        }
        return rows;
    }

    function serializeToMarkdownNodes(el) {
        const nodes = [];
        if (!isVisible(el)) return nodes;

        const tag = el.tagName.toLowerCase();

        // Заголовки
        if (/^h[1-6]$/.test(tag)) {
            const level = parseInt(tag[1], 10);
            const text = el.innerText.replace(/\s+/g, ' ').trim();
            if (text) nodes.push({ type: 'heading', level, text });
            return nodes;
        }

        // Блоки кода
        if (tag === 'pre') {
            const codeEl = el.querySelector('code') || el;
            const codeText = codeEl.innerText.trim();
            const langClass = (codeEl.className || '').match(/language-(\w+)/);
            const lang = langClass ? langClass[1] : '';
            if (codeText) nodes.push({ type: 'code_block', lang, text: codeText });
            return nodes;
        }

        // Таблицы
        if (tag === 'table') {
            const tableRows = parseTable(el);
            if (tableRows.length > 0) nodes.push({ type: 'table', rows: tableRows });
            return nodes;
        }

        // Списки
        if (tag === 'ul' || tag === 'ol') {
            const items = [];
            for (const li of el.children) {
                if (li.tagName.toLowerCase() === 'li' && isVisible(li)) {
                    const txt = li.innerText.replace(/\s+/g, ' ').trim();
                    if (txt) items.push(txt);
                }
            }
            if (items.length > 0) nodes.push({ type: 'list', ordered: tag === 'ol', items });
            return nodes;
        }

        // Цитаты
        if (tag === 'blockquote') {
            const txt = el.innerText.replace(/\s+/g, ' ').trim();
            if (txt) nodes.push({ type: 'quote', text: txt });
            return nodes;
        }

        // Карточки параметров / Grid блоков (часто в карточках моделей VseLLM)
        if (el.classList.contains('grid') || el.classList.contains('row')) {
            // Если карточка состоит из пар «Ключ: Значение»
            const text = el.innerText.replace(/\s+/g, ' ').trim();
            if (text && text.length < 500 && (text.includes(':') || text.includes('USD') || text.includes('₽') || text.includes('токен'))) {
                nodes.push({ type: 'paragraph', text });
                return nodes;
            }
        }

        // Параграфы
        if (tag === 'p') {
            const txt = el.innerText.replace(/\s+/g, ' ').trim();
            if (txt) nodes.push({ type: 'paragraph', text: txt });
            return nodes;
        }

        // Рекурсивный обход детей
        for (const child of el.children) {
            nodes.push(...serializeToMarkdownNodes(child));
        }

        return nodes;
    }

    return {
        h1: h1Text,
        title: pageTitle,
        description: metaDesc,
        nodes: serializeToMarkdownNodes(root)
    };
}
"""


def normalize_urls(urls):
    """
    Фильтрация PDF, внешних доменов и агрессивных дублей query-параметров.
    """
    cleaned = []
    seen = set()

    for u in urls:
        parsed = urlparse(u.strip())
        # Оставляем только основной домен vsellm.ru
        if parsed.netloc != 'vsellm.ru':
            continue
        # Пропускаем PDF и бинарные документы
        if parsed.path.lower().endswith(('.pdf', '.png', '.jpg', '.webp')):
            continue

        # Нормализуем URL: отсекаем query string для страниц статуса, моделей и лендингов
        path = parsed.path.rstrip('/')
        if not path:
            path = '/'

        canonical = urlunparse((parsed.scheme, parsed.netloc, path, '', '', ''))
        if canonical not in seen:
            seen.add(canonical)
            cleaned.append(canonical)

    return sorted(cleaned)


def infer_metadata(url, raw_title, raw_h1, meta_desc):
    """
    Генерирует метаданные frontmatter (id, category, description, tags, filename)
    согласно стандарту github-ai-pr-reviewer.
    """
    parsed = urlparse(url)
    path_parts = [p for p in parsed.path.strip('/').split('/') if p]

    title = raw_h1 or raw_title.replace("VseLLM", "").replace("|", "").replace("—", "").strip()
    if not title:
        title = "VseLLM Documentation"

    # Очистка названия страницы от общих суффиксов
    title = re.sub(r'\s*[|\-–]\s*VseLLM.*$', '', title, flags=re.I).strip()

    # 1. Страницы моделей (/models/{provider}/{model})
    if len(path_parts) >= 3 and path_parts[0] == 'models':
        provider = path_parts[1].upper()
        model_name = path_parts[2]
        doc_id = f"MODEL-{provider}-{model_name.upper().replace('.', '-')}"
        category = "Models"
        tags = ["models", provider.lower(), model_name.lower(), "pricing", "llm-api"]
        filename = f"model-{path_parts[1]}-{model_name}.md"
        if not meta_desc:
            meta_desc = f"Характеристики, лимиты контекста и тарификация модели {model_name} от провайдера {provider}."

    # 2. Блог (/blog/...)
    elif len(path_parts) >= 2 and path_parts[0] == 'blog':
        slug = path_parts[1]
        doc_id = f"BLOG-{slug[:24].upper().replace('-', '_')}"
        category = "Blog & Guides"
        tags = ["blog", "guide", "n8n", "integrations", "use-cases"]
        filename = f"blog-{slug}.md"
        if not meta_desc:
            meta_desc = f"Статья и руководство из блога VseLLM: {title}."

    # 3. Документация (/docs)
    elif path_parts and path_parts[0] == 'docs':
        doc_id = "DOC-API-MAIN"
        category = "API Reference"
        tags = ["docs", "api", "rest", "authentication", "quickstart"]
        filename = "docs-overview.md"
        if not meta_desc:
            meta_desc = "Официальная документация VseLLM API: методы, авторизация, форматы запросов."

    # 4. Страницы статуса (/status, /status/models, /status_page)
    elif any('status' in p for p in path_parts):
        sub = path_parts[-1] if path_parts else "system"
        doc_id = f"STATUS-{sub.upper().replace('_', '-')}"
        category = "Monitoring & Status"
        tags = ["status", "monitoring", "uptime", "availability"]
        filename = f"status-{sub}.md"
        if not meta_desc:
            meta_desc = "Мониторинг доступности API шлюзов, аптайма провайдеров и моделей."

    # 5. Реферальная программа (/referral)
    elif path_parts and path_parts[0] == 'referral':
        doc_id = "INFO-REFERRAL-PROGRAM"
        category = "Billing & Limits"
        tags = ["referral", "bonus", "billing", "partnership"]
        filename = "referral-program.md"
        if not meta_desc:
            meta_desc = "Условия партнерской и реферальной программы VseLLM."

    # 6. Главная страница
    else:
        doc_id = "PAGE-INDEX"
        category = "General"
        tags = ["vsellm", "overview", "gateway", "ai-models"]
        filename = "index-vsellm.md"
        if not meta_desc:
            meta_desc = "Шлюз нейросетей VseLLM: доступ к ведущим LLM через единый OpenAI-совместимый интерфейс."

    return {
        "id": doc_id,
        "title": title or "VseLLM Документация",
        "category": category,
        "description": meta_desc.replace('"', "'").strip(),
        "tags": tags,
        "filename": filename,
        "updated_at": datetime.now().strftime("%Y-%m-%d"),
    }


def format_markdown_table(rows):
    if not rows or len(rows) < 1:
        return ""
    col_count = max(len(r) for r in rows)
    if col_count == 0:
        return ""

    padded = [r + [""] * (col_count - len(r)) for r in rows]
    lines = []

    # Заголовок
    header = "| " + " | ".join(c.replace("\n", " ").replace("|", "\\|").strip() for c in padded[0]) + " |"
    sep = "| " + " | ".join("---" for _ in range(col_count)) + " |"
    lines.append(header)
    lines.append(sep)

    for r in padded[1:]:
        line = "| " + " | ".join(c.replace("\n", " ").replace("|", "\\|").strip() for c in r) + " |"
        lines.append(line)

    return "\n".join(lines)


def render_markdown(meta, nodes, source_url):
    """
    Собирает финальный Markdown-документ с YAML frontmatter.
    """
    tags_formatted = "[" + ", ".join(f'"{t}"' for t in meta["tags"]) + "]"
    
    frontmatter = [
        "---",
        f'id: "{meta["id"]}"',
        f'title: "{meta["title"]}"',
        f'url: "{source_url}"',
        f'category: "{meta["category"]}"',
        f'description: "{meta["description"]}"',
        f'tags: {tags_formatted}',
        f'updated_at: "{meta["updated_at"]}"',
        "---",
        "",
        f"# {meta['title']}",
        "",
    ]

    body_lines = []
    prev_type = None

    for node in nodes:
        ntype = node.get('type')

        if ntype == 'heading':
            level = min(max(node.get('level', 2), 2), 4)  # Уровни ##, ###, ####
            body_lines.append(f"\n{'#' * level} {node['text']}\n")

        elif ntype == 'paragraph':
            body_lines.append(f"{node['text']}\n")

        elif ntype == 'quote':
            body_lines.append(f"> {node['text']}\n")

        elif ntype == 'code_block':
            lang = node.get('lang', '')
            body_lines.append(f"```{lang}\n{node['text']}\n```\n")

        elif ntype == 'list':
            for idx, item in enumerate(node.get('items', []), 1):
                bullet = f"{idx}." if node.get('ordered') else "*"
                body_lines.append(f"{bullet} {item}")
            body_lines.append("")

        elif ntype == 'table':
            table_md = format_markdown_table(node.get('rows', []))
            if table_md:
                body_lines.append(f"\n{table_md}\n")

        prev_type = ntype

    # Убираем дублирование пустых строк
    cleaned_body = re.sub(r'\n{3,}', '\n\n', "\n".join(body_lines)).strip()
    return "\n".join(frontmatter) + cleaned_body + "\n"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    urls = normalize_urls(RAW_URLS)
    print(f"🎯 Исходных URL: {len(RAW_URLS)}")
    print(f"🧹 Канонических уникальных страниц для парсинга: {len(urls)}\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        context = browser.new_context(
            viewport={'width': 1440, 'height': 900},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
        )
        page = context.new_page()

        # Блокировка счетчиков метрик для ускорения прогона
        page.route('**/*', lambda r: r.abort() if any(d in r.request.url for d in BLOCKED_DOMAINS) else r.continue_())

        for idx, url in enumerate(urls, 1):
            print(f"[{idx}/{len(urls)}] Загрузка: {url}")
            try:
                page.goto(url, wait_until='domcontentloaded', timeout=30000)
                page.wait_for_timeout(1000)

                # Прокрутка для триггера ленивой загрузки контента моделей/таблиц
                page.evaluate("""async () => {
                    window.scrollTo(0, document.body.scrollHeight / 2);
                    await new Promise(r => setTimeout(r, 100));
                    window.scrollTo(0, document.body.scrollHeight);
                    await new Promise(r => setTimeout(r, 100));
                    window.scrollTo(0, 0);
                }""")
                page.wait_for_timeout(300)

                data = page.evaluate(EXTRACT_MD_JS)
                meta = infer_metadata(url, data.get('title', ''), data.get('h1', ''), data.get('description', ''))

                markdown_text = render_markdown(meta, data.get('nodes', []), url)

                file_path = OUTPUT_DIR / meta['filename']
                file_path.write_text(markdown_text, encoding='utf-8')
                print(f"  └─> Сохранено: {file_path.name} [ID: {meta['id']}]")

                time.sleep(0.1)

            except Exception as e:
                print(f"  ❌ [Ошибка на {url}]: {e}")

        browser.close()

    print(f"\n🎉 Готово! Все страницы сохранены в каталог '{OUTPUT_DIR.resolve()}'.")
    print("👉 Теперь запустите: python scripts/build_index.py для обновления каталога базы знаний.")


if __name__ == '__main__':
    main()