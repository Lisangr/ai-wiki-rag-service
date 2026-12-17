---
id: "DOCS-INTEGRATIONS_OPENCODE"
title: "Opencode"
url: "https://docs.vsellm.ru/integrations/opencode/"
category: "API Reference & Guides"
description: "Как подключить Opencode к API VseLLM."
tags: ["docs", "integrations-opencode", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Opencode

  

Opencode: современный AI-assistant для разработки с поддержкой множества моделей через единый интерфейс.

   1  

NaN Установка

 

macOS:

 

```python
brew install opencode
```

 

Linux:

 

```python
curl -fsSL https://opencode.ai/install.sh | bash
```

 

Windows:

 

```python
winget install opencode
```

 

Или скачайте последнюю версию с официального сайта.

    2  

NaN Настройка конфига

 

Создайте файл config.json в корне вашего проекта:

  config.json  

```python
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "vsellm": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "VseLLM",
      "options": {
        "baseURL": "https://api.vsellm.ru/v1",
        "apiKey": "your-api-key"
      },
      "models": {
        "anthropic/claude-sonnet-4": {
          "name": "anthropic/claude-sonnet-4"
        },
        "anthropic/claude-opus-4.1": {
          "name": "anthropic/claude-opus-4.1"
        },
        "openai/gpt-5": {
          "name": "openai/gpt-5"
        },
        "deepseek/deepseek-v3.2": {
          "name": "deepseek/deepseek-v3.2"
        },
        "moonshotai/kimi-k2.5": {
          "name": "moonshotai/kimi-k2.5"
        }
      }
    }
  }
}
```

 Копировать      3  

NaN Запуск

 

Запустите Opencode с вашим конфигом:

 

```python
opencode --config config.json
```

 

Или укажите провайдера и модель:

 

```python
opencode --provider vsellm --model anthropic/claude-sonnet-4
```

     

Доступные модели: VseLLM предоставляет доступ к 80+ моделям включая Anthropic Claude, OpenAI GPT, Google Gemini, DeepSeek, Qwen, Grok и другие.

      На этой странице 
* Установка
* Настройка конфига
* Запуск

  
