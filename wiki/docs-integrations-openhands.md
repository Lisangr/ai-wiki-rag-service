---
id: "DOCS-INTEGRATIONS_OPENHANDS"
title: "OpenHands"
url: "https://docs.vsellm.ru/integrations/openhands/"
category: "API Reference & Guides"
description: "Как подключить OpenHands к API VseLLM."
tags: ["docs", "integrations-openhands", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN OpenHands

  

OpenHands (ранее OpenDevin): автономный AI-инженер, способный писать код, исправлять баги и деплоить приложения. Используйте VseLLM как мозговой центр для OpenHands.

   1  

NaN Установка через CLI (рекомендуется)

   

```python
# Установка OpenHands
uv tool install openhands --python 3.12

# Запуск с VseLLM
LLM_API_KEY="sk-..." \
LLM_BASE_URL="https://api.vsellm.ru/v1" \
LLM_MODEL="openai/gpt-5" \
openhands serve
```

     2  

NaN Или через Docker

   

```python
docker run -it --rm --pull=always \
    -e LLM_API_KEY="sk-..." \
    -e LLM_BASE_URL="https://api.vsellm.ru/v1" \
    -e LLM_MODEL="openai/gpt-5" \
    -e AGENT_SERVER_IMAGE_REPOSITORY=ghcr.io/openhands/agent-server \
    -e AGENT_SERVER_IMAGE_TAG=1.26.0-python \
    -e LOG_ALL_EVENTS=true \
    -v /var/run/docker.sock:/var/run/docker.sock \
    -v ~/.openhands:/.openhands \
    -p 3000:3000 \
    --add-host host.docker.internal:host-gateway \
    docker.openhands.dev/openhands/openhands:1.8
```

     3  

NaN Конфигурация через UI

 
* Custom Model: openai/gpt-5
* Base URL: https://api.vsellm.ru/v1
* API Key: Ваш ключ VseLLM

 

В настройках UI включите Advanced и укажите кастомную модель и Base URL.

        На этой странице 
* Установка через CLI (рекомендуется)
* Или через Docker
* Конфигурация через UI

  
