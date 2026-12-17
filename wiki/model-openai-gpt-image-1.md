---
id: "MODEL-OPENAI-GPT-IMAGE-1"
title: "OpenAI: GPT Image 1"
url: "https://vsellm.ru/models/openai/gpt-image-1"
category: "Models"
description: "Доступ к gpt-image-1 через единый API. Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "gpt-image-1", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: GPT Image 1
## OpenAI: GPT Image 1

OpenAI

Модель для генерации и редактирования изображений по текстовому описанию, ориентированная на креативные и дизайнерские задачи.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность модели

## Ценообразование за генерацию 1 изображения

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gpt-image-1 по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gpt-image-1 в ваше приложение.

```
import openai
import base64
import time
from pathlib import Path

# Настройка клиента
client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

# Параметры генерации
prompt = "Сделай человека, который идет к горам"
model = "openai/gpt-image-1"
size = "1024x1024"
n = 1
quality = "low"

# Запрос к API
response = client.images.generate(
    model=model,
    prompt=prompt,
    size=size,
    n=n,
    quality=quality
)

# Создание папки для сохранения
Path("out").mkdir(exist_ok=True)

# Сохранение изображений
for i, img in enumerate(response.data, 1):
    if img.b64_json:
        raw = base64.b64decode(img.b64_json)
        fp = Path("out") / f"openai_{int(time.time())}_{i}.png"
        fp.write_bytes(raw)
        print("Saved:", fp)
```

## Другие модели от OpenAI
