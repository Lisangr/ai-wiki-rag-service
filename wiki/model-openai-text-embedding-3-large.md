---
id: "MODEL-OPENAI-TEXT-EMBEDDING-3-LARGE"
title: "OpenAI: Text Embedding 3 Large"
url: "https://vsellm.ru/models/openai/text-embedding-3-large"
category: "Models"
description: "Доступ к text-embedding-3-large через единый API. Контекст 8k, Latency 9с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "text-embedding-3-large", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: Text Embedding 3 Large
## OpenAI: Text Embedding 3 Large

OpenAI

Высокоточная модель эмбеддингов для семантического поиска, RAG-систем и аналитических задач.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к text-embedding-3-large по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить text-embedding-3-large в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="openai/text-embedding-3-large",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от OpenAI
