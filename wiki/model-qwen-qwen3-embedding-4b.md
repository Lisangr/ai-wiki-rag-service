---
id: "MODEL-QWEN-QWEN3-EMBEDDING-4B"
title: "Qwen: Qwen3 Embedding 4B"
url: "https://vsellm.ru/models/qwen/qwen3-embedding-4b"
category: "Models"
description: "Доступ к qwen3-embedding-4b через единый API. Контекст 33k, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "qwen", "qwen3-embedding-4b", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Qwen: Qwen3 Embedding 4B
## Qwen: Qwen3 Embedding 4B

Qwen

Qwen3 Embedding 4B — специализированная модель семейства Qwen для задач эмбеддинга и ранжирования текста. Унаследовала мультиязычные способности, понимание длинных текстов и навыки рассуждения базовой модели. Подходит для поиска, классификации, кластеризации и извлечения текста.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность модели

## Ценообразование за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к qwen3-embedding-4b по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить qwen3-embedding-4b в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

# Создание embedding для одного текста
response = client.embeddings.create(
    input="Текст для векторизации",
    model="qwen/qwen3-embedding-4b"
)

embedding = response.data[0].embedding
print(f"Embedding dimension: {len(embedding)}")
```

## Другие модели от Qwen
