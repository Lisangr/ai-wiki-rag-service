---
id: "MODEL-META-MUSE-WONDER-1-0"
title: "Meta: Muse Wonder 1.0"
url: "https://vsellm.ru/models/meta/muse-wonder-1.0"
category: "Models"
description: "Доступ к muse-wonder-1.0 через единый API. Контекст 1000k, Latency 6с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "meta", "muse-wonder-1.0", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Meta: Muse Wonder 1.0
## Meta: Muse Wonder 1.0

Meta

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к muse-wonder-1.0 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить muse-wonder-1.0 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="meta/muse-wonder-1.0",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Meta
