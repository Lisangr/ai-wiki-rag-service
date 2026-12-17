---
id: "MODEL-GOOGLE-GEMINI-3-1-FLASH-LITE"
title: "Google: Gemini 3.1 Flash Lite"
url: "https://vsellm.ru/models/google/gemini-3.1-flash-lite"
category: "Models"
description: "Доступ к gemini-3.1-flash-lite через единый API. Контекст 1049k, Latency 2с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "google", "gemini-3.1-flash-lite", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Google: Gemini 3.1 Flash Lite
## Google: Gemini 3.1 Flash Lite

Google

Gemini 3.1 Flash Lite — высокоэффективная мультимодальная модель Google, оптимизированная для низкой задержки и высоких нагрузок. Поддерживает ввод текста, изображений, видео, аудио и PDF. Предназначена для лёгких агентных сценариев, извлечения данных и задач, где критичны скорость и стоимость.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gemini-3.1-flash-lite по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gemini-3.1-flash-lite в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="google/gemini-3.1-flash-lite",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Google
