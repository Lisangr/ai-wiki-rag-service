FROM python:3.11-slim

WORKDIR /app

# Создаем непривилегированного пользователя appuser
RUN groupadd -g 1000 appuser && \
    useradd -u 1000 -g appuser -s /bin/bash -m appuser

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Предзагрузка локальной модели ONNX от имени будущего пользователя, чтобы были права на кэш
RUN mkdir -p /app/.fastembed_cache && chown -R appuser:appuser /app
USER appuser
ENV FASTEMBED_CACHE_PATH=/app/.fastembed_cache

RUN python -c "from fastembed import TextEmbedding; TextEmbedding(model_name='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')"

COPY --chown=appuser:appuser . .

ENV PYTHONUNBUFFERED=1

CMD ["python", "-m", "app.bot"]