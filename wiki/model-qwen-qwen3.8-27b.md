---
id: "MODEL-QWEN-QWEN3-8-27B"
title: "Qwen: Qwen3.8 27B"
url: "https://vsellm.ru/models/qwen/qwen3.8-27b"
category: "Models"
description: "Доступ к qwen3.8-27b через единый API. Контекст 1000k, Latency 1с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "qwen", "qwen3.8-27b", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Qwen: Qwen3.8 27B
## Qwen: Qwen3.8 27B

Qwen

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к qwen3.8-27b по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить qwen3.8-27b в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Qwen
