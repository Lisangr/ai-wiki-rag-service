---
id: "MODEL-XIAOMI-MIMO-V2-5"
title: "Xiaomi: MiMo-V2.5"
url: "https://vsellm.ru/models/xiaomi/mimo-v2.5"
category: "Models"
description: "Доступ к mimo-v2.5 через единый API. Контекст 1049k, Latency 4с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "xiaomi", "mimo-v2.5", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Xiaomi: MiMo-V2.5
## Xiaomi: MiMo-V2.5

Xiaomi

MiMo-V2.5 — нативная омнимодальная модель Xiaomi с производительностью Pro-уровня при вдвое меньшей стоимости инференса. Превосходит MiMo-V2-Omni в мультимодальном восприятии изображений и видео. Контекст 1M токенов позволяет обрабатывать целые документы и сложные задачи в одном проходе.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к mimo-v2.5 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить mimo-v2.5 в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="xiaomi/mimo-v2.5",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Xiaomi
