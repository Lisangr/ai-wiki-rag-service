---
id: "DOCS-ZERO-LOGGING"
title: "Политика конфиденциальности и Zero-Logging"
url: "https://vsellm.ru/documents/politika.pdf"
category: "Security & Privacy"
description: "Гарантии конфиденциальности данных, политика Zero-Data Retention и хранение промптов клиентов."
tags: ["security", "privacy", "zero-logging", "data-retention"]
updated_at: "2026-12-17"
---

# Конфиденциальность и политика Zero-Data Retention

Платформа VseLLM строго соблюдает политику **Zero-Logging**: 
* Промпты клиентов и ответы моделей не сохраняются на постоянные диски шлюза.
* Данные пользователей **не используются** для дообучения или тюнинга базовых языковых моделей (OpenAI, Anthropic, Google).
* Трафик между клиентом и апстрим-провайдерами шифруется на лету, а кэш ответов (Prompt Caching) управляется в рамках защищенного изолированного контура.