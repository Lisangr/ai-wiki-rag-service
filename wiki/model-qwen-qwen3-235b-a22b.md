---
id: "MODEL-QWEN-QWEN3-235B-A22B"
title: "Qwen: Qwen3 235B A22B"
url: "https://vsellm.ru/models/qwen/qwen3-235b-a22b"
category: "Models"
description: "Доступ к qwen3-235b-a22b через единый API. Контекст 128k, Latency 1с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "qwen", "qwen3-235b-a22b", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Qwen: Qwen3 235B A22B
## Qwen: Qwen3 235B A22B

Qwen

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к qwen3-235b-a22b по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить qwen3-235b-a22b в ваше приложение.

```
import requests

url = "https://api.vsellm.ru/v1/chat/completions"
headers = {
    "Authorization": "Bearer your-api-key",
    "Content-Type": "application/json"
}
data = {
    "model": "qwen/qwen3-235b-a22b",
    "messages": [{"role": "user", "content": "Привет!"}],
    "enable_thinking": False
}

resp = requests.post(url, json=data, headers=headers)
print(resp.json()["choices"][0]["message"]["content"])
```

## Другие модели от Qwen
