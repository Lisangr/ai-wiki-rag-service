---
id: "DOCS-INTEGRATIONS-CLAUDE-CODE"
title: "Claude Code"
url: "https://docs.vsellm.ru/integrations/claude-code/"
category: "API Reference & Guides"
description: "Как подключить Claude Code к API VseLLM: переменные окружения ANTHROPIC_BASE_URL и запуск с параметром --model."
tags: ["docs", "integrations", "claude-code", "cli", "anthropic", "vsellm"]
updated_at: "2026-12-17"
---

# Claude Code

Claude Code — это продвинутый CLI-инструмент для работы с моделями Anthropic. С VseLLM вы можете использовать этот инструмент, направляя запросы через наш единый API.

## 1. Установка

Мы рекомендуем использовать npm для установки. Убедитесь, что у вас установлен Node.js.

```bash
npm install -g @anthropic-ai/claude-code
```

## 2. Переменные окружения

Для корректной работы с VseLLM вам нужно переопределить адрес API. Claude Code использует стандартные переменные для OpenAI-совместимых эндпоинтов.

**Bash / Zsh (Mac/Linux):**
```bash
export ANTHROPIC_BASE_URL="https://api.vsellm.ru"
export ANTHROPIC_API_KEY="sk-..."
```

**PowerShell (Windows):**
```powershell
$env:ANTHROPIC_BASE_URL="https://api.vsellm.ru"
$env:ANTHROPIC_API_KEY="sk-..."
```

> **Внимание:** базовый URL должен быть **без `/v1`** на конце. Claude Code не читает переменную `ANTHROPIC_BASE_URL` из файла `settings.json`, её нужно задавать в терминале перед запуском.

## 3. Использование

Запустите инструмент с указанием конкретной модели:

```bash
claude --model anthropic/claude-3-7-sonnet-20250219
```

Обязательно указывайте точное название модели через параметр `--model`, так как имена моделей по умолчанию могут не совпадать.

Или запустите утилиту с конкретным промптом:

```bash
claude "Напиши скрипт на Python для парсинга сайтов"
```