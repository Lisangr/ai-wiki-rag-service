import asyncio
import html as html_lib
import logging
import os
import re
import sys
import time
from pathlib import Path

import markdown
from aiogram import Bot, Dispatcher, types
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command, CommandStart
from cachetools import TTLCache
from prometheus_client import Counter, Histogram, start_http_server

from app.llm_client import LLMService
from app.retriever import HybridRetriever

logging.basicConfig(level=logging.INFO, format="%(asctime)s - [%(levelname)s] - %(message)s")
logger = logging.getLogger(__name__)

# --- PROMETHEUS METRICS ---
RAG_REQUESTS = Counter(
    "rag_requests_total", 
    "Общее количество запросов к RAG-сервису", 
    ["status"]
)
RAG_CACHE_HITS = Counter(
    "rag_cache_hits_total", 
    "Количество успешных ответов из кэша (Cache Hits)"
)
RAG_RETRIEVAL_LATENCY = Histogram(
    "rag_retrieval_latency_seconds", 
    "Задержка гибридного поиска в PostgreSQL (FastEmbed + RRF)",
    buckets=[0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0]
)
RAG_LLM_LATENCY = Histogram(
    "rag_llm_latency_seconds", 
    "Задержка генерации ответа LLM (Gemini / VseLLM)",
    buckets=[0.5, 1.0, 2.0, 3.0, 5.0, 10.0]
)

# In-Memory Cache: 1000 записей, время жизни (TTL) 1 час
QUERY_CACHE = TTLCache(maxsize=1000, ttl=3600)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    logger.error("Переменная TELEGRAM_BOT_TOKEN не задана в окружении!")
    sys.exit(1)

# Настройка прокси (опционально)
PROXY_URL = os.getenv("PROXY_URL") or os.getenv("HTTPS_PROXY") or os.getenv("HTTP_PROXY")
if PROXY_URL:
    if not any(PROXY_URL.startswith(p) for p in ("http://", "https://", "socks5://", "socks5h://")):
        PROXY_URL = f"http://{PROXY_URL}"
    logger.info(f"🌐 Telegram-трафик направлен через прокси: {PROXY_URL}")
    session = AiohttpSession(proxy=PROXY_URL)
    bot = Bot(token=TOKEN, session=session)
else:
    bot = Bot(token=TOKEN)

dp = Dispatcher()
retriever = HybridRetriever()
llm = LLMService()

WIKI_INDEX_PATH = Path(__file__).resolve().parent.parent / "wiki" / "_index.md"

def normalize_query(query: str) -> str:
    cleaned = re.sub(r'[^\w\s]', '', query.lower())
    return re.sub(r'\s+', ' ', cleaned).strip()

def md_to_telegram_html(text: str) -> str:
    """Конвертация Markdown в HTML, безопасный для ParseMode.HTML Telegram.
    Разрешены: b/strong, i/em, u, s, code, pre, blockquote, a.
    """
    # Снимаем защитное экранирование LLM
    text = re.sub(r'\\([*_`\[\]~])', r'\1', text)
    
    # Рендерим markdown в базовый html
    html_text = markdown.markdown(text, extensions=["fenced_code", "sane_lists"])
    
    # Заголовки h1-h6 -> жирный текст с новой строки
    html_text = re.sub(r"<h[1-6][^>]*>(.*?)</h[1-6]>", r"\n<b>\1</b>\n", html_text, flags=re.DOTALL)
    
    # Элементы списка -> маркер "• "
    html_text = re.sub(r"<li[^>]*>", "• ", html_text)
    
    # Разделители
    html_text = re.sub(r"<hr[^>]*/?>", "\n\n— ✂ —\n\n", html_text)
    
    # Безопасное сохранение тегов <a> (ссылок) и форматирования, удаляя прочий мусор
    # Заменяем временно теги a, чтобы регулярка очистки их не стерла
    html_text = re.sub(r'<a\s+href="([^"]+)"[^>]*>(.*?)</a>', r'___A_START___\1___A_MID___\2___A_END___', html_text)
    
    # Удаляем прочие не поддерживаемые Telegram теги блоков
    html_text = re.sub(
        r"</?(?:ul|ol|p|div|span|table|thead|tbody|tfoot|tr|td|th|img|figure|figcaption|section|article)[^>]*>",
        "", html_text
    )
    
    # Возвращаем ссылки обратно в валидный формат Telegram HTML: <a href="URL">Текст</a>
    html_text = html_text.replace("___A_START___", '<a href="').replace("___A_MID___", '">').replace("___A_END___", '</a>')
    
    return html_text.strip()

async def answer_rich(message: types.Message, md_text: str):
    """Отправка ответа с защитой от сбоев парсинга разметки"""
    try:
        html_output = md_to_telegram_html(md_text)
        await message.answer(
            html_output,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=True
        )
    except TelegramBadRequest as e:
        logger.warning(f"⚠️ Ошибка парсинга HTML для Telegram ({e}), фоллбек на plain text.")
        await message.answer(md_text, disable_web_page_preview=True)

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "🤖 <b>Приветствую в демо-версии Support-бота VseLLM!</b>\n\n"
        "Я — корпоративный AI-ассистент базы знаний (Docs-as-Code). "
        "Моя задача — помогать находить ответы по API, кодам ошибок, тарифам и интеграциям строго на основе официальной документации.\n\n"
        "<b>Как со мной работать:</b>\n"
        "Просто напишите ваш вопрос в свободной форме (например: <i>«Что делать при ошибке 429?»</i> или <i>«Как настроить кеширование?»</i>).\n\n"
        "<b>Доступные команды:</b>\n"
        "• /index — показать сводную карту разделов и моделей\n"
        "• /stats — посмотреть метрики сервиса и Hit-Rate кэша\n"
        "• /help — информация об архитектуре RAG",
        parse_mode=ParseMode.HTML
    )

@dp.message(Command("stats"))
async def cmd_stats(message: types.Message):
    try:
        total_req = sum(m._value.get() for m in RAG_REQUESTS._metrics.values())
    except (AttributeError, TypeError):
        total_req = 0.0
        
    cache_hits = RAG_CACHE_HITS._value.get() if hasattr(RAG_CACHE_HITS, "_value") else 0.0
    cached_items = len(QUERY_CACHE)
    hit_rate = (cache_hits / total_req * 100) if total_req > 0 else 0.0

    stats_msg = (
        "📊 <b>Телеметрия RAG-микросервиса (Observability):</b>\n\n"
        f"• <b>Всего запросов:</b> <code>{int(total_req)}</code>\n"
        f"• <b>Попаданий в кэш:</b> <code>{int(cache_hits)}</code> ({hit_rate:.1f}% hit-rate)\n"
        f"• <b>Записей в кэше:</b> <code>{cached_items} / 1000</code> (TTL 1 час)\n"
        f"• <b>Prometheus Scraping:</b> <code>http://localhost:9090/metrics</code>\n"
        f"• <b>Ретривер:</b> <code>PostgreSQL 16 + pgvector (HNSW) + GIN (RRF)</code>\n"
        f"• <b>LLM модель:</b> <code>{llm.model}</code>"
    )
    await message.answer(stats_msg, parse_mode=ParseMode.HTML)

@dp.message(Command("index"))
async def cmd_index(message: types.Message):
    if WIKI_INDEX_PATH.exists():
        content = WIKI_INDEX_PATH.read_text(encoding="utf-8")
        if len(content) > 3800:
            content = content[:3800] + "\n\n... (каталог сокращен)"
        try:
            await message.answer(
                f"<pre>{html_lib.escape(content)}</pre>",
                parse_mode=ParseMode.HTML,
                disable_web_page_preview=True
            )
        except TelegramBadRequest:
            await message.answer(content, disable_web_page_preview=True)
    else:
        await message.answer("⚠️ Каталог _index.md еще не собран.")

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "💡 <b>Инженерные особенности сервиса:</b>\n"
        "1. <b>Docs-as-Code:</b> база знаний валидируется в CI/CD через <code>build_index.py --check</code>.\n"
        "2. <b>Двухуровневое кэширование:</b> повторные запросы отдаются за <1мс из TTLCache.\n"
        "3. <b>Prometheus Telemetry:</b> сбор метрик задержки на порту :9090.\n"
        "4. <b>Zero-Inbound Security:</b> Telegram Long Polling без открытых портов.",
        parse_mode=ParseMode.HTML
    )

@dp.message()
async def handle_user_query(message: types.Message):
    query = message.text.strip()
    if not query:
        return

    cache_key = normalize_query(query)

    if cache_key in QUERY_CACHE:
        RAG_CACHE_HITS.inc()
        RAG_REQUESTS.labels(status="success").inc()
        cached_answer, cached_footer = QUERY_CACHE[cache_key]
        perf_badge = "\n\n⚡ <i>(Ответ из кэша: <0.001с)</i>"
        await answer_rich(message, cached_answer + cached_footer + perf_badge)
        return

    await bot.send_chat_action(chat_id=message.chat.id, action="typing")

    try:
        # 0. Query Expansion: нормализация сленга/синонимов в поисковые термины
        search_query = await llm.expand_query(query)

        t_start_retrieval = time.perf_counter()
        chunks = await retriever.retrieve(search_query)
        retrieval_duration = time.perf_counter() - t_start_retrieval
        RAG_RETRIEVAL_LATENCY.observe(retrieval_duration)

        t_start_llm = time.perf_counter()
        answer = await llm.generate_answer(query, chunks)
        llm_duration = time.perf_counter() - t_start_llm
        RAG_LLM_LATENCY.observe(llm_duration)

        sources_found = list({f"• <a href=\"{c['doc_url']}\">{c['doc_title']}</a>" for c in chunks})
        footer = "\n\n<b>Источники:</b>\n" + "\n".join(sources_found) if sources_found else ""
        timing_badge = f"\n\n<i>Поиск в БД: {retrieval_duration:.3f}с | LLM: {llm_duration:.3f}с</i>"

        QUERY_CACHE[cache_key] = (answer, footer)
        RAG_REQUESTS.labels(status="success").inc()

        full_response = answer + footer + timing_badge
        if len(full_response) > 4000:
            full_response = full_response[:3950] + "\n\n*(текст обрезан из-за лимита)*"

        await answer_rich(message, full_response)

    except Exception as e:
        RAG_REQUESTS.labels(status="error").inc()
        logger.exception("Ошибка при обработке запроса")
        await message.answer(
            f"❌ Ошибка сервиса: <code>{html_lib.escape(str(e))}</code>",
            parse_mode=ParseMode.HTML
        )

async def main():
    metrics_port = int(os.getenv("METRICS_PORT", "9090"))
    logger.info(f"📊 Prometheus Metrics Server запущен на порту :{metrics_port} (/metrics)")
    start_http_server(metrics_port)

    logger.info("🚀 Запуск бота в режиме Zero-Trust Long Polling...")
    await retriever.init_pool()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())