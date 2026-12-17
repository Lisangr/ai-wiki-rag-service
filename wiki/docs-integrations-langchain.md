---
id: "DOCS-INTEGRATIONS_LANGCHAIN"
title: "LangChain"
url: "https://docs.vsellm.ru/integrations/langchain/"
category: "API Reference & Guides"
description: "Как подключить LangChain к API VseLLM."
tags: ["docs", "integrations-langchain", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN LangChain

  

LangChain: фреймворк для разработки приложений на базе больших языковых моделей. VseLLM легко интегрируется с LangChain.

   1  

NaN Установка

   

```python
pip install langchain-openai
```

     2  

NaN Использование

   

```python
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

chat = ChatOpenAI(
    model="openai/gpt-5",
    openai_api_key="sk-...",
    openai_api_base="https://api.vsellm.ru/v1"
)

messages = [
    SystemMessage(content="Ты - полезный ассистент."),
    HumanMessage(content="Как подключить VseLLM к LangChain?")
]

response = chat.invoke(messages)
print(response.content)
```

         На этой странице 
* Установка
* Использование

  
