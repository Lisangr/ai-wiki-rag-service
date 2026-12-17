---
id: "MODEL-META-LLAMA-LLAMA-3-3-70B-INSTRUCT"
title: "Meta: Llama 3.3 70B Instruct"
url: "https://vsellm.ru/models/meta-llama/llama-3.3-70b-instruct"
category: "Models"
description: "Доступ к llama-3.3-70b-instruct через единый API. Контекст 131k, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "meta-llama", "llama-3.3-70b-instruct", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Meta: Llama 3.3 70B Instruct
## Meta: Llama 3.3 70B Instruct

Meta-llama

Открытая мультиязычная модель от Meta (декабрь 2024). 70-миллиардная параметрическая архитектура достигает производительности, сопоставимой с закрытыми моделями вроде GPT-4o и Gemini 1.5 Pro, при значительно меньшей стоимости инференса. Отличается сильными способностями к рассуждениям (50.5% на GPQA) и генерации кода

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к llama-3.3-70b-instruct по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить llama-3.3-70b-instruct в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="meta-llama/llama-3.3-70b-instruct",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```
