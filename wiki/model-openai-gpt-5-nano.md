---
id: "MODEL-OPENAI-GPT-5-NANO"
title: "OpenAI: GPT-5 Nano"
url: "https://vsellm.ru/models/openai/gpt-5-nano"
category: "Models"
description: "Доступ к gpt-5-nano через единый API. Контекст 400k, Latency 1с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "gpt-5-nano", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: GPT-5 Nano
## OpenAI: GPT-5 Nano

OpenAI

Сверхлёгкая модель для простых операций, автодополнения и массовых запросов с минимальными вычислительными затратами.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gpt-5-nano по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gpt-5-nano в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="openai/gpt-5-nano",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от OpenAI
