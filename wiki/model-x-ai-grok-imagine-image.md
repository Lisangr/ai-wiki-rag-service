---
id: "MODEL-X-AI-GROK-IMAGINE-IMAGE"
title: "X.AI: Grok Imagine Image"
url: "https://vsellm.ru/models/x-ai/grok-imagine-image"
category: "Models"
description: "Доступ к grok-imagine-image через единый API. Контекст 66k, Latency 4с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "x-ai", "grok-imagine-image", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# X.AI: Grok Imagine Image
## X.AI: Grok Imagine Image

X-ai

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность модели

## Ценообразование за генерацию 1 изображения

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к grok-imagine-image по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить grok-imagine-image в ваше приложение.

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

model = "x-ai/grok-imagine-image"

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
    fp = Path("out") / f"X.AI: Grok Imagine Image_{int(time.time())}_{i}.png"
    fp.write_bytes(raw)
    print("Saved:", fp)
```

## Другие модели от X-ai
