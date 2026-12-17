---
id: "MODEL-OPENAI-GPT-5-2-CODEX"
title: "OpenAI: GPT-5.2-Codex"
url: "https://vsellm.ru/models/openai/gpt-5.2-codex"
category: "Models"
description: "Доступ к gpt-5.2-codex через единый API. Контекст 400k, Latency 2с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "gpt-5.2-codex", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: GPT-5.2-Codex
## OpenAI: GPT-5.2-Codex

OpenAI

Первая специализированная агентная модель для профессиональной разработки ПО и кибербезопасности, поддерживающая долгосрочное рассуждение, масштабные преобразования кода и расширенные возможности защиты; оптимизирована для выполнения сложных инженерных задач, работы с репозиториями и автоматизации рабочих процессов, обеспечивая высокую точность в задачах, требующих глубокого понимания кода и системной архитектуры.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gpt-5.2-codex по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gpt-5.2-codex в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="openai/gpt-5.2-codex",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от OpenAI
