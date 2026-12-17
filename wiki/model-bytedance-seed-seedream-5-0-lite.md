---
id: "MODEL-BYTEDANCE-SEED-SEEDREAM-5-0-LITE"
title: "ByteDance Seed: Seedream 5 Lite"
url: "https://vsellm.ru/models/bytedance-seed/seedream-5-0-lite"
category: "Models"
description: "Доступ к seedream-5-0-lite через единый API. Latency 33с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "bytedance-seed", "seedream-5-0-lite", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# ByteDance Seed: Seedream 5 Lite
## ByteDance Seed: Seedream 5 Lite

Bytedance-seed

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность модели

## Ценообразование за генерацию 1 изображения

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к seedream-5-0-lite по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить seedream-5-0-lite в ваше приложение.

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

model = "bytedance-seed/seedream-5-0-lite"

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
    fp = Path("out") / f"ByteDance Seed: Seedream 5 Lite_{int(time.time())}_{i}.png"
    fp.write_bytes(raw)
    print("Saved:", fp)
```

## Другие модели от Bytedance-seed
