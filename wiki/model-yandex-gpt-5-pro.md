---
id: "MODEL-YANDEX-GPT-5-PRO"
title: "YandexGPT 5 Pro"
url: "https://vsellm.ru/models/yandex/gpt-5-pro"
category: "Models"
description: "Доступ к gpt5-pro через единый API. Контекст 32k, Latency 1с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "yandex", "gpt-5-pro", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# YandexGPT 5 Pro
## YandexGPT 5 Pro

Yandex

Продвинутая языковая модель с акцентом на работу с русским языком, логические задачи и прикладные бизнес-сценарии. Подходит для корпоративных и локальных решений.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gpt5-pro по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gpt5-pro в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="yandex/gpt-5-pro",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Yandex
