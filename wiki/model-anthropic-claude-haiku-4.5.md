---
id: "MODEL-ANTHROPIC-CLAUDE-HAIKU-4-5"
title: "Anthropic: Claude Haiku 4.5"
url: "https://vsellm.ru/models/anthropic/claude-haiku-4.5"
category: "Models"
description: "Доступ к claude-haiku-4.5 через единый API. Контекст 200k, Latency 1с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "anthropic", "claude-haiku-4.5", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Anthropic: Claude Haiku 4.5
## Anthropic: Claude Haiku 4.5

Anthropic

Лёгкая и высокоэффективная версия Claude 4.5, оптимизированная для скорости и низкой стоимости при хорошей производительности в кодировании и агентских задачах. Haiku 4.5 сочетает близкие к Sonnet‑уровню способности с более быстрыми ответами и экономичным использованием вычислительных ресурсов.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к claude-haiku-4.5 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить claude-haiku-4.5 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="anthropic/claude-haiku-4.5",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Anthropic
