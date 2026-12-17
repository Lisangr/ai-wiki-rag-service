---
id: "DOCS-TOOL_CALLING"
title: "Tool calling"
url: "https://docs.vsellm.ru/tool-calling/"
category: "API Reference & Guides"
description: "Tool calling в API VseLLM: описание тулов, параллельные вызовы, стриминг, обработка ошибок."
tags: ["docs", "tool-calling", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Tool calling

  

Через api.vsellm.ru tool calling работает в едином OpenAI-формате для всех моделей. API сам конвертирует вызовы в нативный формат каждого провайдера (Anthropic tools, Google tools и т.д.) и обратно.

  

Совместимость: openai, google, anthropic, deepseek поддерживают OpenAI-формат tool calling.

  

NaN Базовый запрос

  Python  

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.vsellm.ru/v1",
    api_key="<your-api-key>",
)

response = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[{"role": "user", "content": "What's the weather in Moscow?"}],
    tools=[{
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name"},
                    "units": {"type": "string", "enum": ["celsius", "fahrenheit"]}
                },
                "required": ["city"]
            }
        }
    }],
    max_tokens=200
)

msg = response.choices[0].message

# Модель может сразу вызвать тул без текста (content == "")
if msg.content:
    print("Ответ модели:", msg.content)

# Вызовы функций
if msg.tool_calls:
    for tc in msg.tool_calls:
        print(tc.function.name, tc.function.arguments)
        # {"city":"Moscow"}
```

 Копировать   

NaN Структура тула

     Поле Описание Обязательное     type Всегда "function" да   function.name Имя функции (a-z, A-Z, 0-9, _) да   function.description Что делает тул; влияет на то, выберет ли модель этот тул да   function.parameters JSON Schema параметров да     

NaN Типы тулов (с примерами)

 

NaN 1. Простой тул (одно поле)

  Python  

```python
tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current weather for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name"}
            },
            "required": ["city"]
        }
    }
}]
```

 Копировать   

Модель вызовет: get_weather({"city": "Moscow"})

 

NaN 2. Тул с enum

  Python  

```python
tools = [{
    "type": "function",
    "function": {
        "name": "recommend_movie",
        "description": "Recommend a movie based on preferences",
        "parameters": {
            "type": "object",
            "properties": {
                "genre": {
                    "type": "string",
                    "enum": ["comedy", "drama", "sci-fi", "horror", "action", "documentary"]
                },
                "min_rating": {"type": "number", "description": "Minimum IMDB rating"},
                "language": {"type": "string", "enum": ["any", "russian", "english"]}
            },
            "required": ["genre"]
        }
    }
}]
```

 Копировать   

Модель вызовет: recommend_movie({"genre": "sci-fi", "min_rating": 7.5})

 

NaN 3. Тул со вложенными параметрами (nested JSON)

  Python  

```python
tools = [{
    "type": "function",
    "function": {
        "name": "book_flight",
        "description": "Book a flight ticket",
        "parameters": {
            "type": "object",
            "properties": {
                "passengers": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string"},
                            "age": {"type": "integer"},
                            "has_baggage": {"type": "boolean"}
                        },
                        "required": ["name", "age"]
                    }
                },
                "flight": {
                    "type": "object",
                    "properties": {
                        "from": {"type": "string"},
                        "to": {"type": "string"},
                        "date": {"type": "string"},
                        "class": {"type": "string", "enum": ["economy", "business", "first"]}
                    },
                    "required": ["from", "to", "date"]
                }
            },
            "required": ["passengers", "flight"]
        }
    }
}]
```

 Копировать   

Модель вызовет:

  JSON  

```python
{
  "passengers": [
    {"name": "Ivan Ivanov", "age": 35, "has_baggage": true},
    {"name": "Maria Ivanova", "age": 30, "has_baggage": false}
  ],
  "flight": {
    "from": "Moscow", "to": "Paris",
    "date": "2024-06-15", "class": "business"
  }
}
```

 Копировать   

NaN 4. Поиск в интернете (openai/gpt-5.1 + web_search)

 

Модель openai/gpt-5.1 поддерживает встроенный поиск через {"type": "web_search"}: реальный поиск в интернете без необходимости реализовывать тул на своей стороне:

  Python  

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.vsellm.ru/v1",
    api_key="<your-api-key>"
)

response = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[{"role": "user", "content": "Какая цена у Биткоина сегодня?"}],
    tools=[{"type": "web_search"}],
    max_tokens=300
)

print(response.choices[0].message.content)
# ~$62 500, реальная цена на момент запроса
```

 Копировать    

Важно: web_search это встроенный тул openai/gpt-5.1, он не требует реализации на клиенте. Модель сама ищет в интернете и возвращает ответ. Другие модели используют type: "function", в таком случае выполнение ложится на клиента (см. «Полный цикл» ниже).

  

NaN Полный цикл: вызов → результат → ответ

  Python  

```python
import json
from openai import OpenAI

client = OpenAI(base_url="https://api.vsellm.ru/v1", api_key="<key>")

tools = [{
    "type": "function",
    "function": {
        "name": "search_web",
        "description": "Search the internet",
        "parameters": {
            "type": "object", "properties": {"query": {"type": "string"}},
            "required": ["query"]
        }
    }
}]

# Round 1: модель решает вызвать тул
resp1 = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[{"role": "user", "content": "What is the current Bitcoin price?"}],
    tools=tools, max_tokens=100
)
msg1 = resp1.choices[0].message
tool_call = msg1.tool_calls[0]

# Round 2: подставляем результат тула
search_result = json.dumps({
    "results": [{"title": "BTC price", "snippet": "Bitcoin price today: $108,432"}]
})

resp2 = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[
        {"role": "user", "content": "What is the current Bitcoin price?"},
        msg1,  # сообщение с tool_calls от модели
        {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": search_result
        }
    ],
    tools=tools,
    max_tokens=300
)

print(resp2.choices[0].message.content)
# "The current Bitcoin price is approximately $108,432."
```

 Копировать    

Важно: После получения tool_calls от модели, вы должны вызвать функцию на своей стороне, затем отправить результат обратно с role: "tool" и правильным tool_call_id.

  

NaN Параллельные вызовы (parallel tool calls)

 

Если модель поддерживает (Gemini, GPT-4+), она может вернуть несколько tool_calls в одном ответе:

  Python  

```python
resp = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[{"role": "user", "content": "What's the weather and time in London and Tokyo?"}],
    tools=[
        {"type": "function", "function": {
            "name": "get_weather", "description": "Get weather",
            "parameters": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}
        }},
        {"type": "function", "function": {
            "name": "get_time", "description": "Get current time",
            "parameters": {"type": "object", "properties": {"timezone": {"type": "string"}}, "required": ["timezone"]}
        }}
    ],
    max_tokens=300
)

# В ответе может быть 4 tool_calls:
# get_weather({"city": "London"})
# get_time({"timezone": "Europe/London"})
# get_weather({"city": "Tokyo"})
# get_time({"timezone": "Asia/Tokyo"})

for tc in resp.choices[0].message.tool_calls:
    print(tc.function.name, tc.function.arguments)
```

 Копировать   

NaN Стриминг с tool calls

  Python  

```python
stream = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[{"role": "user", "content": "What's the weather in Rome?"}],
    tools=tools,
    max_tokens=200,
    stream=True
)

tool_calls = {}
for chunk in stream:
    if chunk.choices and (d := chunk.choices[0].delta) and d.tool_calls:
        for tc in d.tool_calls:
            idx = tc.index
            if idx not in tool_calls:
                tool_calls[idx] = {"name": "", "args": ""}
            if tc.function:
                if tc.function.name:
                    tool_calls[idx]["name"] += tc.function.name
                if tc.function.arguments:
                    tool_calls[idx]["args"] += tc.function.arguments

for idx, tc in tool_calls.items():
    print(f"[{idx}] {tc['name']}({tc['args']})")
```

 Копировать   

NaN Обработка ошибок тулов

 

Если тул вернул ошибку, модель корректно обработает ситуацию:

  Python  

```python
# Round 1: модель вызывает тул
resp1 = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[{"role": "user", "content": "What's the weather in Berlin?"}],
    tools=tools, max_tokens=100
)
msg1 = resp1.choices[0].message
tc = msg1.tool_calls[0]

# Round 2: возвращаем ошибку
resp2 = client.chat.completions.create(
    model="openai/gpt-5.1",
    messages=[
        {"role": "user", "content": "What's the weather in Berlin?"},
        msg1,
        {"role": "tool", "tool_call_id": tc.id,
         "content": "ERROR: API rate limit exceeded. Please try again later."}
    ],
    tools=tools, max_tokens=300
)

# Модель вежливо ответит, что сервис временно недоступен
print(resp2.choices[0].message.content)
```

 Копировать   

NaN Правила хорошего тона

 

NaN description: ключевой параметр

 

Чем точнее description, тем чаще модель будет выбирать правильный тул. Плохо:

  Python  

```python
{"description": "Get weather"}
```

 Копировать   

Хорошо:

  Python  

```python
{"description": "Get current weather for a city, including temperature, humidity, and conditions. Use this for any weather-related questions."}
```

 Копировать     1  

NaN required: только обязательное

 

Не включайте в required поля, которые могут быть опциональны. Модель может отказаться вызывать тул, если не может заполнить все required-поля.

    2  

NaN Имена функций без спецсимволов

 

Только латиница, цифры и _. Без пробелов, дефисов, точек.

    

NaN Ограничения

 
* Тул type: "function" с JSON Schema работает для всех моделей через единый OpenAI-формат
* Тулы code_interpreter и retrieval (OpenAI Assistant API) не поддерживаются через chat completions

 

NaN curl пример

  Bash  

```python
curl https://api.vsellm.ru/v1/chat/completions \
  -H "Authorization: Bearer <key>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-5.1",
    "messages": [{"role": "user", "content": "What is the weather in Moscow?"}],
    "tools": [{
      "type": "function",
      "function": {
        "name": "get_weather",
        "description": "Get weather for a city",
        "parameters": {
          "type": "object",
          "properties": {
            "city": {"type": "string"}
          },
          "required": ["city"]
        }
      }
    }],
    "max_tokens": 100
  }'
```

 Копировать       На этой странице 
* Базовый запрос
* Структура тула
* Типы тулов (с примерами)
* 1. Простой тул (одно поле)
* 2. Тул с enum
* 3. Тул со вложенными параметрами (nested JSON)
* 4. Поиск в интернете (openai/gpt-5.1 + web_search)
* Полный цикл: вызов → результат → ответ
* Параллельные вызовы (parallel tool calls)
* Стриминг с tool calls
* Обработка ошибок тулов
* Правила хорошего тона
* description: ключевой параметр
* required: только обязательное
* Имена функций без спецсимволов
* Ограничения
* curl пример

  
