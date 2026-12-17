

https://github.com/user-attachments/assets/15e6b14e-a533-4584-b1cf-60ef28506c88

# AI Wiki RAG Service (Docs-as-Code & Hybrid Search)

[![CI Quality Gate](https://github.com/Lisangr/ai-wiki-rag-service/actions/workflows/ci.yml/badge.svg)](https://github.com/Lisangr/ai-wiki-rag-service/actions/workflows/ci.yml)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![PostgreSQL 16](https://img.shields.io/badge/PostgreSQL-16%20%2B%20pgvector-blue.svg)](https://github.com/pgvector/pgvector)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Корпоративный микросервис базы знаний и AI-ассистента техподдержки.** 
> В качестве демонстрационного кейса проиндексирована публичная документация, коды ошибок, тарифы и каталог моделей AI-шлюза [VseLLM](https://vsellm.ru).

---

## 🌟 Ключевые архитектурные решения (Production-Grade)

1. **Docs-as-Code (Единый источник истины):**
   * Вся база знаний хранится в репозитории в виде структурированных Markdown-файлов (`/wiki/*.md`) с обязательной YAML-спецификацией метаданных (`id`, `category`, `tags`, `description`).
   * Скрипт `scripts/build_index.py` автоматически валидирует контент и генерирует сводный реестр `_index.md`.
   
2. **Гибридный поиск (Hybrid RAG) на уровне SQL:**
   * **Dense (Семантика):** Векторный индекс HNSW по косинусному расстоянию (`vector_cosine_ops`) с эмбеддингами от локального **FastEmbed** (`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, 384 dim, ONNX Runtime на CPU).
   * **Sparse (Точные совпадения):** Полнотекстовый морфологический индекс **GIN** на базе PostgreSQL `tsvector` с объединенной конфигурацией `russian + english`.
   * **RRF (Reciprocal Rank Fusion):** Слияние рангов прямо внутри PostgreSQL через CTE (`dense_search FULL OUTER JOIN sparse_search`), объединяя лучшие стороны векторного и ключевого поиска без сторонних поисковых систем.

3. **Инженерная оптимизация и кэширование (Observability & Performance):**
   * **Двухуровневое кэширование:** In-memory `TTLCache` (на 1 час) для точных совпадений запросов, позволяющий отдавать частые вопросы за **<0.001с** без расхода токенов LLM.
   * **Prometheus Telemetry:** Встроенный фоновый сервер метрик на порту `:9090` (`/metrics`), собирающий гистограммы задержек поиска и счетчики hit-rate.

4. **Безопасность (Zero-Trust Ingress & Hardening):**
   * **Outbound-Only:** Telegram-бот работает исключительно в режиме **Long Polling** (исходящий HTTPS). Нет необходимости открывать входящие порты, настраивать белый IP или Nginx.
   * **Non-Root Containers:** Все сервисы в Docker запущены под непривилегированными пользователями (`appuser`), настроены лимиты ресурсов (CPU/RAM) и ротация логов (3 файла по 10МБ).

5. **CI/CD Quality Gate & Docs-as-Code Sync (GitHub Actions):**
   * `ci.yml` — автоматический линтер (`ruff`), юнит-тесты (`pytest`) и строгая проверка frontmatter через `build_index.py --check` блокируют любые невалидные Pull Request'ы.
   * `sync-wiki.yml` — при каждом пуше в `wiki/**` автоматически исправляет frontmatter (`--fix`), пересобирает `_index.md` и переиндексирует базу знаний в PostgreSQL/pgvector (требуется секрет `DATABASE_URL`).
   * `deploy.yml` — верификация наличия обязательных секретов (`GEMINI_API_KEY`, `TELEGRAM_BOT_TOKEN`, `DATABASE_URL`) перед деплоем.

---

## 📊 Схема архитектуры

```text
[ Разработчик (Git Push) ] 
         │
         ▼
[ GitHub Actions CI/CD ] ──(Валидация & Сборка)──► [ PostgreSQL 16 + pgvector ]
                                                         ▲
                                                         │ (Гибридный RRF поиск)
[ Пользователь в Telegram ] ◄──(Long Polling)──► [ AI Wiki Bot (Docker / Non-root) ]
                                                         │
                                                         └──► [ Google Gemini API ]
```

---

## 🚀 Быстрый старт за 2 минуты

### 1. Подготовка окружения
Скопируйте шаблон конфигурации и укажите ваши ключи:
```bash
cp .env.example .env
```
Отредактируйте `.env`:
* `TELEGRAM_BOT_TOKEN` — токен вашего бота от `@BotFather`
* `GEMINI_API_KEY` — ключ доступа от Google AI Studio (или OpenAI-совместимый ключ VseLLM)
* `PROXY_URL` *(опционально)* — HTTP/SOCKS5 прокси для Telegram и LLM-запросов

### 2. Запуск стека через Docker Compose
```bash
docker compose up --build -d
```
Docker автоматически поднимет PostgreSQL 16, накатит схему из `init.sql`, запустит индексатор для наполнения базы знаний чанками и активирует Telegram-бота.

---

## 🛠 Локальная разработка и тесты

Перед созданием коммита вы можете запустить локальный префлайт-чекер, который полностью эмулирует проверки GitHub Actions:
```bash
python scripts/preflight.py
```

Для автоматического исправления мелких огрехов во frontmatter файлов документации:
```bash
python scripts/build_index.py --fix
```

---

## 📁 Структура проекта

```text
ai-wiki-rag-service/
├── .github/workflows/      # CI/CD пайплайны (ci.yml, sync-wiki.yml, deploy.yml)
├── .env.example            # Шаблон переменных окружения
├── app/
│   ├── bot.py              # Telegram бот (Long Polling, TTLCache, Prometheus, /index /stats /help)
│   ├── llm_client.py       # OpenAI-совместимый клиент (Gemini / VseLLM / любой OpenAI-совместимый API)
│   └── retriever.py        # Гибридный SQL-поиск (pgvector HNSW + GIN tsvector + RRF)
├── scripts/
│   ├── build_index.py      # Валидатор, авто-фикс (--fix) и генератор каталога _index.md
│   ├── ingest_pgvector.py  # Контекстный чанкинг + FastEmbed + запись в PostgreSQL
│   └── preflight.py        # Локальный чекер перед коммитом
├── tests/                  # Pytest юнит-тесты структуры и чанкинга
├── wiki/                   # База знаний в Markdown (Single Source of Truth)
├── parser_vsellm_md.py     # Утилита: Playwright-парсер страниц vsellm.ru -> wiki/*.md (dev-tool, вне requirements)
├── init.sql                # SQL-схема, расширение vector, HNSW и GIN индексы
├── pytest.ini              # Конфигурация pytest (pythonpath, asyncio)
├── Dockerfile              # Non-root образ с предзагруженными весами FastEmbed
├── docker-compose.yml      # Production-конфигурация с лимитами и ротацией логов
├── CONTRIBUTING.md         # Руководство по ведению базы знаний Docs-as-Code
└── requirements.txt        # Зависимости проекта
```

## 📄 Лицензия
Распространяется под условиями лицензии [MIT](LICENSE).
