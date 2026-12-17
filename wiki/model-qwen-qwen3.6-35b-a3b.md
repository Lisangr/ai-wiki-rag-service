---
id: "MODEL-QWEN-QWEN3-6-35B-A3B"
title: "Qwen: Qwen3.6-35B-A3B"
url: "https://vsellm.ru/models/qwen/qwen3.6-35b-a3b"
category: "Models"
description: "Доступ к qwen3.6-35b-a3b через единый API. Контекст 256k, Latency 2с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "qwen", "qwen3.6-35b-a3b", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Qwen: Qwen3.6-35B-A3B
## Qwen: Qwen3.6-35B-A3B

Qwen

Qwen3.6-35B-A3B — открытая мультимодальная модель Alibaba Cloud с 35 млрд параметров (3 млрд активных на токен) на гибридной архитектуре MoE с линейным вниманием. Поддерживает контекст 262K токенов (расширяемый до 1M), ввод текста, изображений и видео, режим рассуждений и function calling.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к qwen3.6-35b-a3b по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить qwen3.6-35b-a3b в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="qwen/qwen3.6-35b-a3b",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Qwen
