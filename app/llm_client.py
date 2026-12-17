import logging
import os
from typing import Any

import httpx
from openai import AsyncOpenAI


class LLMService:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY") or os.getenv("OPENAI_API_KEY", "dummy-key")
        default_base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
        base_url = os.getenv("OPENAI_BASE_URL", default_base_url)
        self.model = os.getenv("LLM_MODEL", "gemini-1.5-flash")

        # Настройка прокси для httpx (чтобы запросы к Gemini не блокировались)
        proxy_url = os.getenv("PROXY_URL") or os.getenv("HTTPS_PROXY") or os.getenv("HTTP_PROXY")
        if proxy_url and not any(proxy_url.startswith(p) for p in ("http://", "https://", "socks5://", "socks5h://")):
            proxy_url = f"http://{proxy_url}"

        http_client = httpx.AsyncClient(proxy=proxy_url) if proxy_url else None

        self.client = AsyncOpenAI(
            base_url=base_url,
            api_key=api_key,
            http_client=http_client
        )

    async def expand_query(self, user_query: str) -> str:
        """Query Expansion: переводит разговорный запрос в ключевые поисковые термины документации"""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Переведи запрос пользователя по документации AI-шлюза VseLLM "
                            "в ключевые поисковые термины, сохранив технический смысл "
                            "(модели, ошибки, интеграции вроде Claude, Cursor, n8n). "
                            "Выдай только ключевые слова без лишних фраз."
                        )
                    },
                    {"role": "user", "content": user_query}
                ],
                temperature=0.0,
                max_tokens=60
            )
            expanded = response.choices[0].message.content.strip()
            return expanded or user_query
        except Exception as e:  # noqa: BLE001 — expansion опционален, при любом сбое используем исходный запрос
            logging.getLogger(__name__).warning(f"Query Expansion failed, используем исходный запрос: {e}")
            return user_query

    async def generate_answer(self, user_query: str, retrieved_chunks: list[dict[str, Any]]) -> str:
        if not retrieved_chunks:
            return (
                "⚠️ В базе знаний не найдено информации по вашему вопросу.\n"
                "Рекомендуется обратиться напрямую в поддержку: @vsellm_support"
            )

        context_blocks = []
        for idx, chunk in enumerate(retrieved_chunks, 1):
            context_blocks.append(
                f"### Источник [{idx}]: {chunk['doc_title']} -> {chunk['section_title']}\n"
                f"URL: {chunk['doc_url']}\n"
                f"Текст:\n{chunk['content']}\n"
            )
        context_str = "\n---\n".join(context_blocks)

        system_prompt = (
            "Ты — строгий корпоративный AI-ассистент базы знаний VseLLM (Docs-as-Code). "
            "Твоя задача — отвечать на вопросы пользователей ИСКЛЮЧИТЕЛЬНО на основе предоставленного ниже контекста из базы данных.\n\n"
            "КРИТИЧЕСКИЕ ПРАВИЛА:\n"
            "1. ИСПОЛЬЗУЙ ТОЛЬКО ФРАГМЕНТЫ ИЗ КОНТЕКСТА. Запрещено использовать любые собственные знания о VseLLM, сайтах или моделях, полученные во время обучения.\n"
            "2. Если в предоставленном контексте нет прямого ответа на вопрос пользователя, ты ОБЯЗАН ответить: "
            "'В текущей базе знаний VseLLM нет информации по вашему вопросу.' и предложить эскалацию в поддержку (@vsellm_support).\n"
            "3. Не додумывай параметры, цены, команды и ссылки. Все ссылки бери строго из полей URL контекста.\n"
            "4. Форматируй ответ без заголовков ###, используя жирный текст и блоки кода."
        )

        user_content = (
            f"Контекст из документации:\n{context_str}\n\n"
            f"Вопрос пользователя: {user_query}"
        )

        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            temperature=0.1
        )
        return response.choices[0].message.content
