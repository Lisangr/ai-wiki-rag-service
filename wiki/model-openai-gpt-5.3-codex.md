---
id: "MODEL-OPENAI-GPT-5-3-CODEX"
title: "OpenAI: GPT-5.3-Codex"
url: "https://vsellm.ru/models/openai/gpt-5.3-codex"
category: "Models"
description: "Доступ к gpt-5.3-codex через единый API. Контекст 400k, Latency 110с, Интеграция за 5 минут, оплата в рублях. Стабильная работа без VPN, простая интеграция (OpenAI-compatible) и закрывающие документы для юрлиц."
tags: ["models", "openai", "gpt-5.3-codex", "pricing", "llm-api"]
updated_at: "2026-12-17"
---

# OpenAI: GPT-5.3-Codex
## OpenAI: GPT-5.3-Codex

OpenAI

Наиболее продвинутая агентная модель для кодирования, объединяющая фронтальные возможности GPT-5.2-Codex с рассуждениями и профессиональными знаниями GPT-5.2; на 25% быстрее предшественника, демонстрирует рекордные результаты на SWE-Bench Pro и Terminal-Bench 2.0, поддерживает интерактивное взаимодействие в реальном времени и способна выполнять долгосрочные задачи с исследованием, использованием инструментов и сложным исполнением.

Чтобы сгенерировать ключ, авторизуйтесь и пополните баланс

## Производительность

## Ценообразование ₽ за 1M токенов

## Хронология

## Модальности

## Функциональные и технические возможности

## Как получить доступ к gpt-5.3-codex по API

#### Пополните баланс и получите API-ключ

#### Приступайте к работе

Используйте любой SDK, совместимый с OpenAI, чтобы встроить gpt-5.3-codex в ваше приложение.

```
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="openai/gpt-5.3-codex",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

## Другие модели от OpenAI
