---
id: "MODEL-OPENAI-TEXT-EMBEDDING-3-SMALL"
title: "OpenAI: Text Embedding 3 Small"
url: "https://vsellm.ru/models/openai/text-embedding-3-small"
category: "Models"
description: "Доступ к text-embedding-3-small через единый API. Контекст 8k, Latency 1с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "text-embedding-3-small", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: Text Embedding 3 Small
## OpenAI: Text Embedding 3 Small

OpenAI

Компактная модель для генерации эмбеддингов, оптимизированная для поиска, кластеризации и рекомендаций при низкой стоимости.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность модели

## Ценообразование за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к text-embedding-3-small по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить text-embedding-3-small в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

# Создание embedding для одного текста
response = client.embeddings.create(
    input="Текст для векторизации",
    model="openai/text-embedding-3-small"
)

embedding = response.data[0].embedding
print(f"Embedding dimension: {len(embedding)}")
```

## Другие модели от OpenAI
