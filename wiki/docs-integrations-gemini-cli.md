---
id: "DOCS-INTEGRATIONS_GEMINI_CLI"
title: "Gemini CLI"
url: "https://docs.vsellm.ru/integrations/gemini-cli/"
category: "API Reference & Guides"
description: "Как подключить Gemini CLI к API VseLLM."
tags: ["docs", "integrations-gemini-cli", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Gemini CLI

  

Используйте мощные модели Google Gemini прямо из терминала через VseLLM.

   1  

NaN Установка

   

```python
pip install chatblade
```

     2  

NaN Настройка и запуск

   

```python
OPENAI_API_KEY="sk-..." \
chatblade --openai-base-url "https://api.vsellm.ru/v1" \
  -c "google/gemini-3.1-pro-preview" "Ваш запрос"
```

  

При необходимости укажите прокси:

   

```python
HTTP_PROXY="http://прокси:порт" \
OPENAI_API_KEY="sk-..." \
chatblade --openai-base-url "https://api.vsellm.ru/v1" \
  -c "google/gemini-3.1-pro-preview" "Ваш запрос"
```

         На этой странице 
* Установка
* Настройка и запуск

  
