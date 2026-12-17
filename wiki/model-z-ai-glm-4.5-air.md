---
id: "MODEL-Z-AI-GLM-4-5-AIR"
title: "Z.AI: GLM 4.5 Air"
url: "https://vsellm.ru/models/z-ai/glm-4.5-air"
category: "Models"
description: "Доступ к glm-4.5-air через единый API. Контекст 131k, Latency 4с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "z-ai", "glm-4.5-air", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# Z.AI: GLM 4.5 Air
## Z.AI: GLM 4.5 Air

Z-Ai

Компактная версия мощной семейства GLM‑4.5 с меньшим числом параметров (~106 млрд) и гибридным режимом (thinking и non‑thinking). Предназначена для эффективной генерации текста, рассуждений и agent‑задач при низких вычислительных затратах и доступности открытого кода.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к glm-4.5-air по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить glm-4.5-air в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="z-ai/glm-4.5-air",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от Z-Ai
