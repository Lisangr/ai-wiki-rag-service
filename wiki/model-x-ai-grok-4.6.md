---
id: "MODEL-X-AI-GROK-4-6"
title: "X.AI: Grok 4.6"
url: "https://vsellm.ru/models/x-ai/grok-4.6"
category: "Models"
description: "Доступ к grok-4.6 через единый API. Контекст 500k, Latency 2с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "x-ai", "grok-4.6", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# X.AI: Grok 4.6
## X.AI: Grok 4.6

X-ai

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к grok-4.6 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить grok-4.6 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="x-ai/grok-4.6",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от X-ai
