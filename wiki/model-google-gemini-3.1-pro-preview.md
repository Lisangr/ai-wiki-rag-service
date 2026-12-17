---
id: "MODEL-GOOGLE-GEMINI-3-1-PRO-PREVIEW"
title: "Google: Gemini 3.1 Pro Preview"
url: "https://vsellm.ru/models/google/gemini-3.1-pro-preview"
category: "Models"
description: "Доступ к gemini-3.1-pro-preview через единый API. Контекст 1049k, Latency 18с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "google", "gemini-3.1-pro-preview", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Google: Gemini 3.1 Pro Preview
## Google: Gemini 3.1 Pro Preview

Google

Превью-версия флагманской мультимодальной модели Gemini 3.1 Pro от Google, объединяющая улучшенное логическое мышление, расширенные возможности инженерии ПО и надёжность агентных сценариев; поддерживает контекст до 1 млн токенов, нативную работу с изображениями/видео и оптимизирована для сложных многошаговых задач с низкой задержкой.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gemini-3.1-pro-preview по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gemini-3.1-pro-preview в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="google/gemini-3.1-pro-preview",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Google
