---
id: "DOCS-INTEGRATIONS_KILO_CODE"
title: "Kilo Code"
url: "https://docs.vsellm.ru/integrations/kilo-code/"
category: "API Reference & Guides"
description: "Как подключить Kilo Code к API VseLLM."
tags: ["docs", "integrations-kilo-code", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Kilo Code

  

Kilo Code: VS Code extension и CLI для AI-программирования. Поддерживает OpenAI-совместимые провайдеры.

   1  

NaN Установка

 

Установите расширение из VS Code Marketplace (найдите "Kilo Code") или CLI:

   

```python
npm install -g @kilocode/cli
```

     2  

NaN Подключение VseLLM

 

VS Code: Settings → Connect provider → OpenAI Compatible → укажите Base URL, API Key и Model ID.

 

CLI: запустите с переменными окружения:

   

```python
OPENAI_API_KEY="sk-..." \
OPENAI_BASE_URL="https://api.vsellm.ru/v1" \
kilo run --model "openai/gpt-5" "запрос"
```

  

В некоторых регионах требуется прокси:

   

```python
HTTP_PROXY="http://прокси:порт" \
OPENAI_API_KEY="sk-..." \
OPENAI_BASE_URL="https://api.vsellm.ru/v1" \
kilo run --model "openai/gpt-5" "запрос"
```

         На этой странице 
* Установка
* Подключение VseLLM

  
