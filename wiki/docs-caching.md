---
id: "DOCS-CACHING"
title: "Кеширование"
url: "https://docs.vsellm.ru/caching/"
category: "API Reference & Guides"
description: "Sticky credential и кеширование токенов в Responses API VseLLM."
tags: ["docs", "caching", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Кеширование

   

NaN Sticky credential и кеширование токенов

 

VseLLM поддерживает два механизма оптимизации запросов: sticky credential (привязка к провайдеру) и кеширование токенов (cached tokens). Эти механизмы позволяют ускорить ответы и снизить стоимость повторяющихся запросов.

  

NaN Sticky credential

 

При использовании Responses API с параметром previous_response_id VseLLM запоминает, через какой credential (провайдер) был выполнен первый запрос, и перенаправляет последующие запросы того же диалога на тот же credential. Это гарантирует, что весь диалог обрабатывается одним экземпляром модели.

  PythonКопировать 

```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-your-key",
    base_url="https://api.vsellm.ru/v1"
)

# Шаг 1: без previous_response_id, round-robin выбирает credential
r1 = client.responses.create(
    model="openai/gpt-5",
    input="Hello! Tell me a short joke.",
    store=True,
    user="conv-123",
)

# Шаг 2: proxy предпочитает credential из r1 (Responses API sticky)
# затем fallback на session-sticky (user="conv-123")
r2 = client.responses.create(
    model="openai/gpt-5",
    input="Continue our conversation.",
    previous_response_id=r1.id,  # ← привязка к тому же credential
    store=True,
    user="conv-123",
)
```

   

Как это работает: Когда вы передаёте previous_response_id, VseLLM сохраняет привязку к credential, обработавшему первый запрос. Без previous_response_id выбор credential осуществляется по round-robin среди доступных провайдеров для данной модели.

  

NaN Кеширование токенов (cached tokens)

 

Многие модели поддерживают кеширование входных токенов: если вы отправляете повторяющийся контекст (system prompt, историю диалога), провайдер может закешировать его и не пересчитывать заново. Это отражается в поле cached_tokens в ответе API.

  Пример ответа с cached_tokensКопировать 

```python
ResponseUsage(
    input_tokens=259,
    input_tokens_details=InputTokensDetails(
        cached_tokens=256  # ← 256 токенов из кеша
    ),
    output_tokens=63,
    total_tokens=322
)
```

   

На что обратить внимание: cached_tokens это количество токенов, которые были прочитаны из кеша провайдера (кеш на стороне модели). Это не связано с sticky credential, это независимая оптимизация на уровне модели.

  

NaN Проверка работы кеширования

 

Чтобы убедиться, что кеширование работает, проверьте поле usage.input_tokens_details.cached_tokens в ответе API. Если значение больше 0, кеш используется.

  Python: проверка cached_tokensКопировать 

```python
r = client.responses.create(
    model="openai/gpt-5",
    input="Your prompt with repeated context",
    store=True,
)

if r.usage and r.usage.input_tokens_details:
    cached = r.usage.input_tokens_details.cached_tokens
    if cached:
        print(f"Кеш использован: {cached} токенов")
    else:
        print("Кеш не использован")
```

  

NaN Рекомендации

   1  

NaN Используйте previous_response_id

 

Для поддержания диалога всегда передавайте previous_response_id: это гарантирует, что модель «помнит» контекст и используется тот же credential.

    2  

NaN Повторяйте user для sticky по сессии

 

Указывайте одинаковый user для всех запросов одного пользователя. Если previous_response_id недоступен (например, первая реплика), VseLLM использует session-sticky по user.

    3  

NaN Проверяйте cached_tokens

 

Следите за полем cached_tokens в usage: если оно больше 0, значит повторяющиеся токены не пересчитываются, что ускоряет ответ.

    4  

NaN Store: True для хранения истории

 

Включайте store=True: это сохраняет историю диалога на сервере и позволяет API корректно выстраивать привязки по previous_response_id.

        На этой странице 
* Sticky credential и кеширование токенов
* Sticky credential
* Кеширование токенов (cached tokens)
* Проверка работы кеширования
* Рекомендации
* Используйте previous_response_id
* Повторяйте user для sticky по сессии
* Проверяйте cached_tokens
* Store: True для хранения истории

  
