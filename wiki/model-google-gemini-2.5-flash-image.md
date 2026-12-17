---
id: "MODEL-GOOGLE-GEMINI-2-5-FLASH-IMAGE"
title: "Google: Gemini 2.5 Flash Image"
url: "https://vsellm.ru/models/google/gemini-2.5-flash-image"
category: "Models"
description: "Доступ к gemini-2.5-flash-image через единый API. Контекст 33k, Latency 8с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "google", "gemini-2.5-flash-image", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Google: Gemini 2.5 Flash Image
## Google: Gemini 2.5 Flash Image

Google

Модель для генерации и редактирования изображений, работающая на базе Gemini 2.5 Flash с балансом цены и качества. Поддерживает генерацию изображений по описанию, локальные изменения и мульти-тёрн взаимодействие с изображениями.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность модели

## Ценообразование за генерацию 1 изображения

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gemini-2.5-flash-image по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gemini-2.5-flash-image в ваше приложение.

```
import openai
import base64
import time
from pathlib import Path

# ====== КЛИЕНТ ======

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

# ====== ПАРАМЕТРЫ ======

model = "google/gemini-2.5-flash-image"

prompt = (
    "Сгенерируй фотореалистичный цветок оранжевой лилии "
    "на зеленом фоне, без текста, формат 1024x1024"
)

size = "1024x1024"
n = 1
quality = "low"

# ====== ЗАПРОС В /images/generations ======

response = client.images.generate(
    model=model,
    prompt=prompt,
    size=size,
    n=n,
    quality=quality
)

# ====== СОХРАНЕНИЕ ======

Path("out").mkdir(exist_ok=True)

if not response.data:
    raise RuntimeError("В ответе нет изображений")

for i, img in enumerate(response.data, 1):
    if not img.b64_json:
        continue

    raw = base64.b64decode(img.b64_json)
    fp = Path("out") / f"Google: Gemini 2.5 Flash Image_{int(time.time())}_{i}.png"
    fp.write_bytes(raw)
    print("Saved:", fp)
```

## Другие модели от Google
