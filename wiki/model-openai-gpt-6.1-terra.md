---
id: "MODEL-OPENAI-GPT-6-1-TERRA"
title: "OpenAI: GPT-6.1 Terra"
url: "https://vsellm.ru/models/openai/gpt-6.1-terra"
category: "Models"
description: "Доступ к gpt-6.1-terra через единый API. Контекст 1100k, Latency 3с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "gpt-6.1-terra", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: GPT-6.1 Terra
## OpenAI: GPT-6.1 Terra

OpenAI

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gpt-6.1-terra по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gpt-6.1-terra в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="openai/gpt-6.1-terra",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от OpenAI
