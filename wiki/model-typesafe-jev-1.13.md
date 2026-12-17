---
id: "MODEL-TYPESAFE-JEV-1-13"
title: "TypeSafe: Jev 1.13"
url: "https://vsellm.ru/models/typesafe/jev-1.13"
category: "Models"
description: "Доступ к jev-1.13 через единый API. Контекст 262k, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "typesafe", "jev-1.13", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# TypeSafe: Jev 1.13
## TypeSafe: Jev 1.13

Typesafe

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к jev-1.13 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить jev-1.13 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="typesafe/jev-1.13",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Typesafe
