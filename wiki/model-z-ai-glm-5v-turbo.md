---
id: "MODEL-Z-AI-GLM-5V-TURBO"
title: "Z.AI: GLM 5V Turbo"
url: "https://vsellm.ru/models/z-ai/glm-5v-turbo"
category: "Models"
description: "Доступ к glm-5v-turbo через единый API. Контекст 203k, Latency 5с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "z-ai", "glm-5v-turbo", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Z.AI: GLM 5V Turbo
## Z.AI: GLM 5V Turbo

zAI

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к glm-5v-turbo по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить glm-5v-turbo в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="z-ai/glm-5v-turbo",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от zAI
