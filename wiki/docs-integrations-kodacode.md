---
id: "DOCS-INTEGRATIONS_KODACODE"
title: "Kodacode"
url: "https://docs.vsellm.ru/integrations/kodacode/"
category: "API Reference & Guides"
description: "Как подключить Kodacode, плагин для VS Code и CLI, к API VseLLM."
tags: ["docs", "integrations-kodacode", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Kodacode

  

Kodacode: AI-ассистент для разработчиков в виде плагина для VS Code и терминального CLI-агента. Используйте модели VseLLM прямо из вашей IDE или терминала.

   1  

NaN Установка

 

Установите CLI глобально через npm:

   

```python
npm install -g @kodadev/koda-cli
```

  

Или установите расширение Kodacode из маркетплейса VS Code.

    2  

NaN Настройка провайдера

 

Для CLI задайте переменные окружения:

   

```python
export KODA_API_KEY="sk-..."
export KODA_API_BASE="https://api.vsellm.ru/v1"
export KODA_MODEL="openai/gpt-5.1"
```

  

Для VS Code откройте Settings → Extensions → Kodacode и укажите те же параметры: API Key, API Base URL и Model.

    3  

NaN Запуск

 

Запустите CLI:

   

```python
koda -p "Объясни структуру этого проекта"
```

  

В VS Code откройте панель Kodacode и начните диалог: все запросы будут обрабатываться через VseLLM.

        На этой странице 
* Установка
* Настройка провайдера
* Запуск

  
