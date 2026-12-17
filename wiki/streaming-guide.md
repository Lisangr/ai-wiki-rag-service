---
id: "WIKI-STREAM-001"
title: "Руководство по стримингу (Server-Sent Events)"
url: "https://vsellm.ru/docs/streaming"
category: "Integration Guide"
description: "Протокол SSE, уменьшение задержки TTFT, сбор статистики usage в стриме и гарантии Zero-Data Retention."
tags: ["streaming", "sse", "realtime", "tokens", "usage", "zero-logging"]
updated_at: "2026-12-15"
---

## Архитектура Server-Sent Events (SSE)
Для уменьшения задержки Time-To-First-Token (TTFT) API поддерживает стандартный протокол SSE. При передаче флага `"stream": true` ответ передается порциями (чанками) в формате `data: {"choices": [{"delta": {"content": "..."}}]}`.

## Завершение стрима и статистика токенов
В конце генерации передается маркер `data: [DONE]`.
* Чтобы получить итоговую статистику по затраченным токенам в стриме, передавайте параметр:
  ```json
  "stream_options": {"include_usage": true}
  ```
* В последнем чанке перед маркером `[DONE]` вернется объект `usage` с полями `prompt_tokens`, `completion_tokens` и `total_tokens`.

## Разрыв соединения и Zero-Data Retention
Если клиент обрывает TCP-соединение до получения маркера `[DONE]`, шлюз немедленно останавливает генерацию на стороне апстрима для экономии баланса. Платформа соблюдает политику Zero-Logging: промпты клиентов не сохраняются на постоянные диски шлюза и не используются для дообучения.
