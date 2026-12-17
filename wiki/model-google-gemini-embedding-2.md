---
id: "MODEL-GOOGLE-GEMINI-EMBEDDING-2"
title: "Google: Gemini Embedding 2"
url: "https://vsellm.ru/models/google/gemini-embedding-2"
category: "Models"
description: "Доступ к gemini-embedding-2 через единый API. Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "google", "gemini-embedding-2", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Google: Gemini Embedding 2
## Google: Gemini Embedding 2

Google

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность модели

## Ценообразование за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gemini-embedding-2 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gemini-embedding-2 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

# Создание embedding для одного текста
response = client.embeddings.create(
    input="Текст для векторизации",
    model="google/gemini-embedding-2"
)

embedding = response.data[0].embedding
print(f"Embedding dimension: {len(embedding)}")
```

## Другие модели от Google
