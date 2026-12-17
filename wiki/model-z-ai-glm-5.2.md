---
id: "MODEL-Z-AI-GLM-5-2"
title: "Z.AI: GLM 5.2"
url: "https://vsellm.ru/models/z-ai/glm-5.2"
category: "Models"
description: "Доступ к glm-5.2 через единый API. Контекст 1000k, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "z-ai", "glm-5.2", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Z.AI: GLM 5.2
## Z.AI: GLM 5.2

zAI

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к glm-5.2 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить glm-5.2 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="z-ai/glm-5.2",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от zAI
