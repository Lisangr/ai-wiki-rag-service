---
id: "MODEL-MOONSHOTAI-KIMI-K3"
title: "MoonshotAI: Kimi K3"
url: "https://vsellm.ru/models/moonshotai/kimi-k3"
category: "Models"
description: "Доступ к kimi-k3 через единый API. Контекст 1049k, Latency 5с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "moonshotai", "kimi-k3", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# MoonshotAI: Kimi K3
## MoonshotAI: Kimi K3

MoonshotAI

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к kimi-k3 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить kimi-k3 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="moonshotai/kimi-k3",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от MoonshotAI
