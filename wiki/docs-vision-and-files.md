---
id: "DOCS-VISION_AND_FILES"
title: "Vision и отправка файлов"
url: "https://docs.vsellm.ru/vision-and-files/"
category: "API Reference & Guides"
description: "Как отправить изображения и PDF в мультимодальные модели через API VseLLM: Responses API и Chat Completions."
tags: ["docs", "vision-and-files", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Vision и отправка файлов

   Вы можете отправлять изображения и документы в модели, поддерживающие Vision, через стандартный OpenAI-совместимый API. Все файлы (картинки, PDF) передаются внутри массива content сообщения пользователя с типом image_url, используя Data URI (Base64) или публичные URL.  Сравнение API 

VseLLM поддерживает два подхода к отправке файлов. Выберите тот, который подходит вашему сценарию.

   API / Провайдер OpenAI Gemini Claude   Responses API/v1/responses  PDF + PNG   PDF + PNG   PDF + PNG    Chat Completions/v1/chat/completions  PNGPDF требует конвертации   PDF + PNG   PNGPDF требует конвертации     Рекомендуется Responses API: /v1/responses 

Универсальный способ для всех провайдеров. Использует типы input_text, input_file (для PDF) и input_image (для картинок).

 Отправка PDF (любой провайдер)  Python  

```python
import requests
import base64

API_KEY = "your-api-key"

with open("document.pdf", "rb") as f:
    pdf_b64 = base64.b64encode(f.read()).decode("utf-8")

response = requests.post(
    "https://api.vsellm.ru/v1/responses",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "model": "openai/gpt-5.4",  # или google/gemini-3.1-pro-preview, anthropic/claude-sonnet-4.5
        "input": [
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": "Сделай краткую выжимку из этого документа."},
                    {
                        "type": "input_file",
                        "filename": "document.pdf",
                        "file_data": f"data:application/pdf;base64,{pdf_b64}"
                    }
                ]
            }
        ]
    }
)

data = response.json()
if 'output' in data and data['output']:
    for item in data['output']:
        if 'content' in item:
            for c in item['content']:
                if c.get('type') == 'output_text':
                    print(c.get('text'))
```

 Копировать   Отправка PNG (любой провайдер)  Python  

```python
import requests
import base64

API_KEY = "your-api-key"

with open("image.png", "rb") as f:
    img_b64 = base64.b64encode(f.read()).decode("utf-8")

response = requests.post(
    "https://api.vsellm.ru/v1/responses",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "model": "openai/gpt-5.4",  # или любая другая vision-модель
        "input": [
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": "Опиши, что на этой картинке."},
                    {
                        "type": "input_image",
                        "image_url": f"data:image/png;base64,{img_b64}"
                    }
                ]
            }
        ]
    }
)

data = response.json()
if 'output' in data and data['output']:
    for item in data['output']:
        if 'content' in item:
            for c in item['content']:
                if c.get('type') == 'output_text':
                    print(c.get('text'))
```

 Копировать    Классический Chat Completions API: /v1/chat/completions 

Стандартный OpenAI-совместимый эндпоинт. PDF отправляется через image_url с MIME-типом application/pdf (только Gemini, для Claude не работает). Изображения передаются через стандартный image_url с PNG/JPEG (все модели).

 PDF в Gemini через Chat Completions  Важно: Этот способ работает только для Gemini. Claude не принимает PDF через Chat Completions. Для Claude используйте Responses API с input_file или конвертацию PDF → PNG.   Python  

```python
import openai
import base64

client = openai.OpenAI(api_key="your-api-key", base_url="https://api.vsellm.ru/v1")

with open("document.pdf", "rb") as f:
    pdf_b64 = base64.b64encode(f.read()).decode("utf-8")

response = client.chat.completions.create(
    model="google/gemini-3.1-pro-preview",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Сделай краткую выжимку из этого документа."},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:application/pdf;base64,{pdf_b64}"
                    }
                }
            ]
        }
    ]
)
print(response.choices[0].message.content)
```

 Копировать   PNG в любую модель  Python  

```python
import openai
import base64

client = openai.OpenAI(api_key="your-api-key", base_url="https://api.vsellm.ru/v1")

with open("image.png", "rb") as f:
    img_b64 = base64.b64encode(f.read()).decode("utf-8")

response = client.chat.completions.create(
    model="openai/gpt-5.2",  # работает с любой vision-моделью
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Опиши, что на этой картинке."},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{img_b64}"
                    }
                }
            ]
        }
    ]
)
print(response.choices[0].message.content)
```

 Копировать   Конвертация PDF в PNG (OpenAI и Claude в Chat Completions) 

Если ваша модель не поддерживает PDF напрямую в Chat Completions (OpenAI, Claude), конвертируйте страницы в изображения:

  Почему так? OpenAI и Claude поддерживают PDF как file input в Responses API, но в /v1/chat/completions поддержка PDF недоступна. Gemini принимает PDF напрямую через image_url с application/pdf. Если PDF не проходит через конкретный клиент, проверьте прямой запрос к API или конвертируйте страницы в изображения.   Python  

```python
import openai
import base64
import io
import fitz  # pip install pymupdf
from PIL import Image

client = openai.OpenAI(api_key="your-api-key", base_url="https://api.vsellm.ru/v1")

content_blocks = [{"type": "text", "text": "Сделай выжимку из этого PDF."}]

doc = fitz.open("document.pdf")
for page in doc:
    pix = page.get_pixmap(dpi=200)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    png_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    content_blocks.append({
        "type": "image_url",
        "image_url": {"url": f"data:image/png;base64,{png_b64}"}
    })

response = client.chat.completions.create(
    model="openai/gpt-4o",
    messages=[{"role": "user", "content": content_blocks}]
)
print(response.choices[0].message.content)
```

 Копировать   Форматы {"type": "file", "file": {...}} не поддерживаются. Используйте input_file (Responses API) или image_url (Chat Completions).    
