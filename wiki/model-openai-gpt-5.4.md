---
id: "MODEL-OPENAI-GPT-5-4"
title: "OpenAI: GPT-5.4"
url: "https://vsellm.ru/models/openai/gpt-5.4"
category: "Models"
description: "Доступ к gpt-5.4 через единый API. Контекст 1050k, Latency 5с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "gpt-5.4", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: GPT-5.4
## OpenAI: GPT-5.4

OpenAI

Новейшая флагманская модель OpenAI, объединяющая возможности GPT-5.2 и GPT-5.3-Codex; поддерживает контекст до 1 млн токенов, нативное компьютерное использование, встроенный поиск инструментов и компактизацию контекста, обеспечивая высокое качество в кодировании, мультимодальных задачах и многошаговых агентных рабочих процессах.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gpt-5.4 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gpt-5.4 в ваше приложение.

```
from openai import OpenAI

client = OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

try:
    response = client.responses.create(
        model="openai/gpt-5.4",
        tools=[{"type": "web_search_preview"}],
        input="Tell me a three sentence bedtime story about a unicorn."
    )

    print(response.output_text)

except Exception as e:
    print("Ошибка:", e)
```

## Другие модели от OpenAI
