---
id: "MODEL-BYTEDANCE-SEED-SEEDREAM-5-0-PRO"
title: "ByteDance Seed: Seedream 5 Pro"
url: "https://vsellm.ru/models/bytedance-seed/seedream-5-0-pro"
category: "Models"
description: "Доступ к seedream-5-0-pro через единый API. Latency 66с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "bytedance-seed", "seedream-5-0-pro", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# ByteDance Seed: Seedream 5 Pro
## ByteDance Seed: Seedream 5 Pro

Bytedance-seed

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность модели

## Ценообразование за генерацию 1 изображения

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к seedream-5-0-pro по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить seedream-5-0-pro в ваше приложение.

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

model = "bytedance-seed/seedream-5-0-pro"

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
    fp = Path("out") / f"ByteDance Seed: Seedream 5 Pro_{int(time.time())}_{i}.png"
    fp.write_bytes(raw)
    print("Saved:", fp)
```

## Другие модели от Bytedance-seed
