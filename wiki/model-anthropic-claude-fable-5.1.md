---
id: "MODEL-ANTHROPIC-CLAUDE-FABLE-5-1"
title: "Anthropic: Claude Fable 5.1"
url: "https://vsellm.ru/models/anthropic/claude-fable-5.1"
category: "Models"
description: "Доступ к claude-fable-5.1 через единый API. Контекст 1000k, Latency 7с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "anthropic", "claude-fable-5.1", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Anthropic: Claude Fable 5.1
## Anthropic: Claude Fable 5.1

Anthropic

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к claude-fable-5.1 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить claude-fable-5.1 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="anthropic/claude-fable-5.1",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Anthropic
