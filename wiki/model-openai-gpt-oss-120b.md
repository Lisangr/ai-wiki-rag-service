---
id: "MODEL-OPENAI-GPT-OSS-120B"
title: "OpenAI: gpt-oss-120b"
url: "https://vsellm.ru/models/openai/gpt-oss-120b"
category: "Models"
description: "Доступ к gpt-oss-120b через единый API. Контекст 131k, Latency 3с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "gpt-oss-120b", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: gpt-oss-120b
## OpenAI: gpt-oss-120b

OpenAI

Крупная открытая модель с расширенными возможностями рассуждения и генерации текста, ориентированная на сложные исследовательские и enterprise-сценарии.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gpt-oss-120b по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gpt-oss-120b в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от OpenAI
