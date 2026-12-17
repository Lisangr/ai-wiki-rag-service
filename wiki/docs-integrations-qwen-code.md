---
id: "DOCS-INTEGRATIONS_QWEN_CODE"
title: "Qwen Code"
url: "https://docs.vsellm.ru/integrations/qwen-code/"
category: "API Reference & Guides"
description: "Как подключить Qwen Code к API VseLLM."
tags: ["docs", "integrations-qwen-code", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Qwen Code

  

Qwen Code: AI-ассистент для программирования от Alibaba. Подключив VseLLM, вы получаете доступ к 80+ моделям (GPT-5, Claude 4.5, Gemini, DeepSeek и др.) через единый интерфейс.

  💡  Экономия: Используйте VseLLM вместо стандартных провайдеров и платите только за фактические токены по выгодным тарифам.     1  

NaN Установка

 

macOS:

   

```python
brew install qwen-code
```

  

Linux:

   

```python
curl -fsSL https://qwen-code.ai/install.sh | sh
```

  

Windows:

   

```python
winget install qwen-code
```

     2  

NaN Способ 1: Через интерфейс (простой)

 

Запустите Qwen Code:

   

```python
qwen
```

  

В появившемся окне:

 
* Выберите OpenAI Compatible
* Введите Base URL: https://api.vsellm.ru/v1
* Введите ваш API ключ (начинается на sk-...)
* Выберите модель (например, qwen/qwen3.6-plus)

 

Qwen Code автоматически создаст конфиг и сохранит его.

    3  

NaN Способ 2: Ручная настройка

 

Создайте или отредактируйте файл ~/.qwen/settings.json:

   

```python
{
  "env": {
    "QWEN_CUSTOM_API_KEY_OPENAI_HTTPS_API_VSELLM_RU_V1": "ваш-апи-ключ"
  },
  "modelProviders": {
    "openai": [
      {
        "id": "qwen/qwen3.6-plus",
        "name": "qwen/qwen3.6-plus",
        "baseUrl": "https://api.vsellm.ru/v1",
        "envKey": "QWEN_CUSTOM_API_KEY_OPENAI_HTTPS_API_VSELLM_RU_V1"
      }
    ]
  },
  "security": {
    "auth": {
      "selectedType": "openai"
    }
  },
  "model": {
    "name": "qwen/qwen3.6-plus"
  },
  "$version": 3,
  "ide": {
    "hasSeenNudge": true
  }
}
```

    

Замените ваш-апи-ключ на ваш ключ VseLLM (начинается на sk-...).

     4  

NaN Запуск

 

Запустите Qwen Code:

   

```python
qwen
```

         На этой странице 
* Установка
* Способ 1: Через интерфейс (простой)
* Способ 2: Ручная настройка
* Запуск

  
