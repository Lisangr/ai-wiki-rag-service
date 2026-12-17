---
id: "DOCS-MODELS"
title: "Модели"
url: "https://docs.vsellm.ru/models/"
category: "API Reference & Guides"
description: "Текстовые модели, эмбеддинги, распознавание речи и генерация изображений в API VseLLM: параметры и примеры кода."
tags: ["docs", "models", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Модели

  

Пример запроса и параметры провайдера для модели каждого типа. Модели с вашими ценами в разделе «Модели» консоли, модели, доступные ключу, возвращает GET /v1/models.

  

NaN Текстовые модели

 

Используются для работы с текстом: генерация, анализ, классификация, суммаризация и другие задачи.

  Выберите модель   Anthropic: Claude Fable 5             POST /v1/chat/completions   Параметры запроса Интегрирован в роутерAnthropic ClaudetemperatureКонтроль креативности (число, автоматически форсируется на 1.0 при включённом thinking)top_pЯдерная выборка (число)max_tokensЛимит токенов (целое число, по умолчанию: 4096 если не задано)stopСтоп-слова (строка или массив, маппится на stop_sequences)streamПотоковый режим (булево)toolsМассив инструментов (полная конверсия, включая функцию и custom)tool_choiceВыбор инструмента (маппится в режим Anthropic)reasoning_effortУсилие рассуждения (маппится на thinking.budget_tokens: "minimal"→1000, "low"→5000, "medium"→15000, "high"→30000, "none"→отключено)Дополнительные параметры (extra_body)

Передаются в поле extra_body запроса.

top_kчисло (Top-K семплирование)thinkingобъект {type: "enabled"|"disabled"}Известные проблемы и ограничения
* temperature принудительно ставится на 1.0 при включённом thinking
* max_tokens устанавливается на 4096, если не задан
* Отсутствует режим JSON или JSON Schema

     Python   

```python
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.chat.completions.create(
    model="anthropic/claude-fable-5",
    messages=[
        {"role": "user", "content": "Привет!"}
    ]
)

print(response.choices[0].message.content)
```

 Копировать       

NaN Эмбеддинги

 

Преобразование текста в числовые векторы для поиска и RAG.

  Выберите модель   Google: Gemini Embedding 001             POST /v1/embeddings   Пропускается через роутерGoogle Gemini Embeddingshttps://generativelanguage.googleapis.com/v1beta/models/{model}:embedContentcontentКонтент для векторизации (объект {parts: array} (текст для векторизации), макс. 2048 токенов)taskTypeТип задачи (опционально, "RETRIEVAL_QUERY" | "RETRIEVAL_DOCUMENT" | "SEMANTIC_SIMILARITY" | "CLASSIFICATION" | "CLUSTERING" | "QUESTION_ANSWERING" | "FACT_VERIFICATION" | "CODE_RETRIEVAL_QUERY")titleЗаголовок для задачи RETRIEVAL_DOCUMENT (строка, опционально)outputDimensionalityКоличество измерений выходного эмбеддинга (опционально, по умолчанию: 3072, рекомендуется: 3072 | 1536 | 768)    Python  

```python
import openai

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

response = client.embeddings.create(
    model="google/gemini-embedding-001",
    input="Текст для векторизации"
)

embedding = response.data[0].embedding
print(f"Embedding dimension: {len(embedding)}")
```

 Копировать       

NaN Аудио

 

Работа с аудио (Speech-to-Text).

  Выберите модель   Загрузка...             POST /v1/audio/transcriptions       Python  

```python
import openai
from pathlib import Path

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

audio_path = Path("speech.mp3")

with audio_path.open("rb") as audio_file:
    response = client.audio.transcriptions.create(
        file=audio_file,
        model="openai/whisper-1"
    )

print("Распознанный текст:")
print(response.text)
```

 Копировать       

NaN Изображения

 

Генерация изображений по текстовому описанию.

  Выберите модель   ByteDance Seed: Seedream 4.5             POST /v1/images/generations   Пропускается через роутерOpenAI GPT Imagehttps://api.openai.com/v1/images/generationspromptПромпт для генерации (строка, обязательно, макс. 32000 символов для GPT-образных, 4000 для dall-e-3, 1000 для dall-e-2)nКоличество изображений (целое число 1-10, dall-e-3 поддерживает только n=1)sizeРазмер изображения (GPT Image: "auto"|"1024x1024"|..., dall-e-3: "1024x1024"|..., dall-e-2: "256x256"|...)qualityКачество (GPT Image: "auto"|"high"|"medium"|"low", dall-e-3: "hd"|"standard", dall-e-2: "standard")output_formatФормат выходного изображения ("png" | "jpeg" | "webp", только GPT Image)output_compressionСжатие для webp/jpeg (0-100, только GPT Image, по умолчанию: 100)backgroundФон ("transparent" | "opaque" | "auto", только GPT Image)moderationУровень модерации ("auto" | "low", только GPT Image)styleСтиль ("vivid" | "natural", только dall-e-3)response_formatФормат ответа ("url" | "b64_json", dall-e-2/3, GPT Image всегда возвращает b64)streamПотоковый режим, прогрессивная генерация (булево, только GPT Image)partial_imagesКоличество частичных изображений в потоке (0-3, только GPT Image)userИдентификатор конечного пользователя (строка, опционально)    Python  

```python
import openai
import base64
import time
from pathlib import Path

client = openai.OpenAI(
    api_key="your-api-key",
    base_url="https://api.vsellm.ru/v1"
)

model = "bytedance-seed/seedream-4.5"

prompt = (
    "Сгенерируй фотореалистичный цветок оранжевой лилии "
    "на зеленом фоне, без текста, формат 1024x1024"
)

size = "1024x1024"
n = 1
quality = "low"

response = client.images.generate(
    model=model,
    prompt=prompt,
    size=size,
    n=n,
    quality=quality
)

Path("out").mkdir(exist_ok=True)

if not response.data:
    raise RuntimeError("В ответе нет изображений")

for i, img in enumerate(response.data, 1):
    if not img.b64_json:
        continue

    raw = base64.b64decode(img.b64_json)
    fp = Path("out") / f"Image_{int(time.time())}_{i}.png"
    fp.write_bytes(raw)
    print("Saved:", fp)
```

 Копировать      

NaN Поддерживаемые размеры изображений

 

Модель google/gemini-3.1-flash-image-preview поддерживает следующие разрешения:

 
* 1:1: 512×512, 1024×1024, 2048×2048, 4096×4096
* 1:4: 256×1024
* 2:3: 848×1264, 1696×2528, 3392×5056
* 3:2: 1264×848, 2528×1696, 5056×3392
* 3:4: 896×1200, 1792×2400, 3584×4800
* 4:1: 1024×256
* 4:3: 1200×896, 2400×1792, 4800×3584
* 4:5: 464×576, 928×1152, 1856×2304, 3712×4608
* 5:4: 576×464, 1152×928, 2304×1856, 4608×3712
* 9:16: 384×688, 768×1376, 1536×2752, 3072×5504
* 16:9: 688×384, 1376×768, 2752×1536, 5504×3072
* 21:9: 1584×672, 3168×1344, 6336×2688

 

NaN Параметры генерации (temperature, top_p, seed)

 

Для Gemini-моделей изображений вы можете передавать дополнительные параметры через extra_body. Это работает для обоих эндпоинтов: /v1/images/generations и /v1/images/edits. Для OpenAI-моделей (gpt-image-1) эти параметры не поддерживаются.

     Параметр Тип По умолч. Допустимые значения Описание     temperature float 1.0 0.0–2.0 Параметр масштабирования логитов перед softmax. Чем выше значение, тем более равномерным становится распределение вероятностей токенов, что увеличивает случайность выбора. При 0.0 выбирается токен с максимальной вероятностью (argmax decoding).   top_p float 1.0 0.0–1.0 Nucleus sampling: на каждом шаге выбирается минимальный набор токенов, суммарная вероятность которых превышает p. Затем из этого набора семплируется следующий токен. При 1.0 учитываются все токены, при 0.1 только самые вероятные.   seed int — любое целое Начальное значение для генератора псевдослучайных чисел (PRNG). При одинаковом seed + прочих равных параметрах последовательность случайных чисел повторяется, что делает генерацию детерминированной.      

Примечание: Рекомендуется изменять только один из параметров: temperature или top_p, но не оба одновременно, так как они влияют на один и тот же механизм семплирования. Для детерминированной генерации используйте seed совместно с temperature=0.0.

   Python  

```python
response = client.images.generate(
    model="google/gemini-3.1-flash-image-preview",
    prompt="...",
    size="1024x1024",
    n=1,
    extra_body={
        "temperature": 0.8,   # float [0.0–2.0]  умолч. 1.0, выше = креативнее
        "top_p": 0.9,         # float [0.0–1.0]  умолч. 1.0, ядерное семплирование
        "seed": 42,           # int, seed для PRNG (детерминированность)
    },
)
```

 Копировать         На этой странице 
* Текстовые модели
* Эмбеддинги
* Аудио
* Изображения
* Поддерживаемые размеры изображений
* Параметры генерации (temperature, top_p, seed)

  
