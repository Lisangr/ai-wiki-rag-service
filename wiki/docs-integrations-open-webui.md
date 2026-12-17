---
id: "DOCS-INTEGRATIONS_OPEN_WEBUI"
title: "Open WebUI"
url: "https://docs.vsellm.ru/integrations/open-webui/"
category: "API Reference & Guides"
description: "Как установить Open WebUI и подключить его к API VseLLM."
tags: ["docs", "integrations-open-webui", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Open WebUI

  

Open WebUI: мощный и гибкий веб-интерфейс для работы с LLM. Он предоставляет удобный UI для чата, админ-панель, поддержку нескольких моделей и многое другое. С VseLLM вы получаете доступ к 80+ моделям через единый интерфейс.

   1  

NaN Подготовка и запуск Open WebUI

 

Перед запуском установите Docker Desktop (или Docker Engine) и убедитесь, что Docker запущен:

   

```python
docker --version
docker ps
```

  

Запустите Open WebUI контейнером:

   

```python
docker run -d -p 3000:8080 \
  -e HF_HUB_OFFLINE=1 \
  --add-host=host.docker.internal:host-gateway \
  -v open-webui:/app/backend/data \
  --name open-webui \
  ghcr.io/open-webui/open-webui:main
```

  

Проверьте, что контейнер поднялся, затем откройте интерфейс:

   

```python
docker ps
open http://localhost:3000
```

    

Полезные команды: docker logs -f open-webui, docker restart open-webui, docker stop open-webui.

     2  

NaN Подключение VseLLM

 

Откройте http://localhost:3000 в браузере. При первом запуске будет предложено создать админ-аккаунт.

 

Перейдите в Settings → External Connections и добавьте VseLLM:

 
* API Base URL: https://api.vsellm.ru/v1
* API Key: ваш ключ VseLLM (начинается на sk-...)

  ⚠️ VseLLM подключается как внешнее API-соединение. Используйте публичный URL https://api.vsellm.ru/v1.     3  

NaN Выбор модели

 

В левом верхнем углу выберите модель из списка доступных. VseLLM предоставляет модели:

 
* openai/gpt-5: флагманская модель
* anthropic/claude-sonnet-4.5: Claude 4.5
* deepseek/deepseek-v3.2: мощная open-source модель
* google/gemini-3.8-flash: Gemini 3.8
* И ещё 80+ моделей!

     

Админ-панель: В разделе Admin Settings вы можете управлять пользователями, настраивать лимиты и просматривать статистику использования.

      На этой странице 
* Подготовка и запуск Open WebUI
* Подключение VseLLM
* Выбор модели

  
