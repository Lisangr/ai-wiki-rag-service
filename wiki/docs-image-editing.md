---
id: "DOCS-IMAGE_EDITING"
title: "Редактирование изображений"
url: "https://docs.vsellm.ru/image-editing/"
category: "API Reference & Guides"
description: "Редактирование изображений через /v1/images/edits в API VseLLM: модели, параметры, примеры."
tags: ["docs", "image-editing", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Редактирование изображений

   

NaN Изменение изображений через текстовое описание

 

VseLLM поддерживает редактирование существующих изображений по текстовому промпту через эндпоинт /v1/images/edits. Вы можете изменять фон, добавлять или удалять объекты, менять стиль изображения.

  

NaN Доступные модели

 

Для редактирования изображений поддерживаются следующие модели:

 
* OpenAI: openai/gpt-image-1-mini и openai/gpt-image-1.
* Google Gemini: google/gemini-2.5-flash-image, google/gemini-3-pro-image-preview и google/gemini-3.1-flash-image-preview.

 

Оба провайдера поддерживают внесение высококачественных правок, включая изменение объектов, работу с фоном и стилизацию. Модели с приставками mini или flash лучше подходят для быстрых массовых правок (так как они дешевле и быстрее), в то время как базовые и pro версии идеальны для сложных творческих задач, где важна высокая детализация.

 

NaN Формат запроса

 

Отправьте POST-запрос на /v1/images/edits с multipart/form-data телом. Обязательные поля: image (в формате PNG), prompt (текст изменений) и model. Опционально: mask (PNG-маска: чёрный: область редактирования, белый: сохранить), size (например 1024x1024) и n (количество вариантов).

 

Для простых задач достаточно указать model, image и prompt, модель сама определит, как применить изменения. Используйте маску, если нужно изменить только конкретную область изображения.

 

NaN Множественные изображения на входе

 

Модели Google Gemini поддерживают передачу нескольких изображений на вход через массив. Просто передайте список байтов в поле image:

  Python  

```python
images = [
    Path("img1.png").read_bytes(),
    Path("img2.png").read_bytes(),
    Path("img3.png").read_bytes(),
]

response = client.images.edit(
    model="google/gemini-3.1-flash-image-preview",
    image=images,
    prompt="Объедини эти изображения в одно",
    n=1,
    size="1024x1024",
)
```

 Копировать   

NaN Дополнительные параметры (extra_body)

 

Для Gemini-моделей вы можете передавать temperature [0.0–2.0], top_p [0.0–1.0] и seed через extra_body. Все три параметра работают. Полное описание в разделе Изображения → Параметры генерации.

  Python  

```python
response = client.images.edit(
    model="google/gemini-3.1-flash-image-preview",
    image=image_data,
    prompt="Добавь горы на задний план вместо неба",
    n=1,
    size="1024x1024",
    extra_body={
        "temperature": 0.7,   # работает
        "top_p": 0.9,         # работает
        "seed": 123,          # int, seed для PRNG
    },
)
```

 Копировать   

NaN Пример кода

   Python  

```python
import openai
import base64
import time
from pathlib import Path

# Настройка клиента
client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

# Путь к исходному изображению (обязательно PNG)
image_path = "input.png"

# Опционально: маска (PNG, чёрный = прозрачная область, белый = сохранить)
# mask_path = "mask.png"

prompt = "Добавь горы на задний план вместо неба"

# OpenAI модель (сложные правки, высокое качество)
model = "openai/gpt-image-1-mini"
# Или используйте Gemini (быстрее и дешевле для простых задач):
# model = "google/gemini-2.5-flash-image"
n = 1
size = "1024x1024"

with open(image_path, "rb") as f:
    image_data = f.read()

# mask_data = open(mask_path, "rb").read() if Path(mask_path).exists() else None

response = client.images.edit(
    image=image_data,
    prompt=prompt,
    model=model,
    n=n,
    size=size,
    # mask=mask_data,
)

# Сохранение результатов
Path("out").mkdir(exist_ok=True)
for i, img in enumerate(response.data, 1):
    if img.b64_json:
        raw = base64.b64decode(img.b64_json)
        fp = Path("out") / f"edit_{int(time.time())}_{i}.png"
        fp.write_bytes(raw)
        print("Saved:", fp)
    elif img.url:
        print("URL:", img.url)
```

 Копировать        На этой странице 
* Изменение изображений через текстовое описание
* Доступные модели
* Формат запроса
* Множественные изображения на входе
* Дополнительные параметры (extra_body)
* Пример кода

  
