---
id: "DOCS-INTEGRATIONS_OPENCLAW"
title: "OpenClaw"
url: "https://docs.vsellm.ru/integrations/openclaw/"
category: "API Reference & Guides"
description: "Как подключить агента OpenClaw к API VseLLM: конфигурация, модели, частые ошибки."
tags: ["docs", "integrations-openclaw", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN OpenClaw

    

Официальная документация OpenClaw: docs.openclaw.ai

  

OpenClaw: мощный open-source агент, который завоевал популярность благодаря своей гибкости и способности выполнять сложные задачи автономно.

   1  

NaN Установка

   

```python
curl -fsSL https://openclaw.bot/install.sh | bash -s -- --no-onboard
```

  

Зачем это нужно: OpenClaw написан на Node.js и требует глобальной установки в систему. Этот единый скрипт автоматически скачает нужную версию среды выполнения (Node.js v22) и установит сам пакет openclaw, чтобы вы могли вызывать его из любого места в терминале.

    2  

NaN Конфигурация (~/.openclaw/openclaw.json)

 

Файл конфигурации определяет "мозг" агента. По умолчанию он не создаётся, вам нужно создать его вручную.

 

Зачем это нужно: Без этого файла OpenClaw не знает, к какой нейросети подключаться и какой ключ использовать. baseUrl указывает агенту обращаться к API VseLLM, api: "openai-completions" говорит использовать стандартный формат запросов, а блок models фиксирует доступные лимиты контекста.

 

Вставьте туда следующий рабочий эталон конфигурации:

   

Строгий парсер JSON: OpenClaw использует сверхстрогую проверку формата (Zod). apiKey обязана быть прямой строкой. В массиве models запрещены любые сторонние ключи вроде reasoning или input. Шаг вправо, шаг влево, и модель отбрасывается, сбрасывая лимит токенов в дефолтные 4096.

    

```python
{
  "models": {
    "mode": "merge",
    "providers": {
      "custom-api-vsellm-ru": {
        "baseUrl": "https://api.vsellm.ru/v1",
        "apiKey": "sk-ВАШ_КЛЮЧ",
        "api": "openai-completions",
        "models": [
          {
            "id": "deepseek/deepseek-v3.2",
            "name": "deepseek/deepseek-v3.2",
            "contextWindow": 128000,
            "maxTokens": 4096
          }
        ]
      }
    }
  },
  "tools": {
    "byProvider": {
      "custom-api-vsellm-ru": {
        "deny": ["*"]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "custom-api-vsellm-ru/deepseek/deepseek-v3.2"
      }
    }
  }
}
```

  

Блок tools.byProvider.deny: ["*"] жёстко запрещает агенту использовать встроенные утилиты файловой системы. Это нужно, чтобы бот не уходил в бесконечные циклы чтения системных файлов (вроде SOUL.md) и общался с вами напрямую.

    3  

NaN Проверка подключения

   

```python
# Исправление проблем со схемой JSON
openclaw doctor --fix

# Список подхваченных моделей и их контекстное окно
openclaw models list
```

  

Зачем это нужно: Команда doctor проверит ваш свежий файл openclaw.json на предмет скрытых опечаток в структуре JSON и попытается их исправить. Команда models list устанавливает тестовое соединение с VseLLM. Если интеграция прошла успешно, она выдаст таблицу с моделью deepseek-v3.2 и подтвердит лимит контекста в 128k токенов.

    4  

NaN Как общаться с ботом?

 

Самый простой способ: общаться прямо в терминале:

   

```python
openclaw tui
```

  

Зачем это нужно: Запускает локальную оболочку чата прямо в вашем окне терминала. Это самый быстрый способ протестировать бота, проверить, как он вызывает функции и читает файлы, без необходимости сразу настраивать сторонние мессенджеры.

  

Также вы можете привязать агента к Telegram-боту, добавив в корневой конфиг openclaw.json блок:

   

```python
{
  "channels": {
    "telegram": {
      "enabled": true,
      "botToken": "XXXXXXXXX:YYYYYYYYYYYYYYYYYYYYYYYYYYYYY"
    }
  }
}
```

  

Зачем это нужно: Привязка к Telegram позволяет боту работать в фоновом режиме (если запущен gateway-сервис). Вам больше не нужно держать открытым терминал: вы можете давать агенту задачи с телефона, а он будет автономно кодить и выполнять их на вашем сервере.

    5  

NaN Запуск как фоновый сервис (systemd)

 

Для серверного деплоя без интерфейса используйте openclaw gateway через systemd.

   

```python
cat > /etc/systemd/system/openclaw.service << 'EOF'
[Unit]
Description=OpenClaw Gateway Service
After=network.target

[Service]
Type=simple
User=root
ExecStart=/usr/bin/openclaw gateway
Restart=always
RestartSec=10
Environment=NODE_ENV=production

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable --now openclaw
```

  

Зачем это нужно: Если запустить бота для Telegram банальной командой openclaw gateway, то при закрытии SSH-сессии или окна терминала бот умрёт. Systemd-юнит превращает это в системный фоновый процесс. Бот будет автоматически стартовать при перезагрузке сервера и подниматься в случае неожиданных падений благодаря параметру Restart=always.

      

Важно: Никогда не пытайтесь устанавливать deepseek-r1 в качестве основного агента для Telegram или чата. R1: модель с цепочкой рассуждений (reasoning model), которая на стороне OpenRouter/VseLLM обрушит весь шлюз OpenClaw 400 ошибкой при попытке передать ей встроенные penalty-параметры. Используйте строго V3.2.

  

NaN Рекомендуемые модели для OpenClaw

 

Используйте deepseek/deepseek-v3.2 в качестве основного агента. Это самая стабильная модель, которая полностью поддерживает Tool Calls, Streaming и Penalty Parameters, встроенные в ядро OpenClaw.

   

```python
# Модель ID                               | Контекст
# deepseek/deepseek-v3.2                  | 128k  ✅ рекомендуется
# anthropic/claude-sonnet-4.5             | 200k  ✅ рекомендуется
# openai/gpt-5                            | 128k
# openai/gpt-5-nano                       | 128k  (простые чаты)
# google/gemini-3.8-flash                 | 1M
# qwen/qwen3-235b-a22b                    | 128k
```

  

NaN Решение возможных проблем

   Gateway service not running / Сервис падает при старте       

Вызовите дебаг командой openclaw gateway status --deep. Главные причины:

 
* Конфликт портов (EADDRINUSE): какой-то другой инстанс или софт (например, локальный Ollama) занял нужный порт.
* Падение парсера конфига: проверьте синтаксис openclaw.json через openclaw doctor.

      No replies / Бот не отвечает в Telegram группе       

Проверьте статус каналов: openclaw channels status --probe. Если пишет "connected", но ответов нет, убедитесь, что в Telegram (через BotFather) у бота выключен Privacy Mode. По умолчанию OpenClaw игнорирует сообщения в группах, если нет прямого упоминания бота ("mention required").

      Ошибка: Connection Refused / http вместо https       

Проверьте, что вы используете https в Base URL. VseLLM работает только по защищённому протоколу:

 

"baseUrl": "https://api.vsellm.ru/v1" ✅

 

"baseUrl": "http://api.vsellm.ru/v1" ❌

      Агент обрезает контекст: openclaw models list показывает 4k       

OpenClaw использует крайне строгий парсер формата конфигурации. Если вы добавили в раздел models нестандартные ключи (например, `"reasoning": false` или `"input": ["text"]`), валидатор крашнется, отбросит всю вашу кастомную конфигурацию и откатится на безопасные настройки с лимитом в 4096 токенов.

 

Решение: уберите всю отсебятину из models, оставьте строго id, name, contextWindow и maxTokens. Затем перезагрузите шлюз.

      Спам "TypeError: fetch failed" в логах       

Помечается как Non-fatal: gateway не падает. Это heartbeat или Telegram-polling в момент нестабильной сети. Ограничьте активные часы:

 

openclaw config set agents.defaults.heartbeat '{"every":"30m","activeHours":{"start":"08:00","end":"22:00"}}'

 

Логи без шума: journalctl -u openclaw -f | grep -v "Non-fatal"

      Config invalid: Legacy keys после обновления       

OpenClaw перемещает некоторые ключи между версиями. Автоматическое исправление:

 

openclaw doctor --fix

      Какую модель выбрать?       

Для задач, требующих сложной логики (например, написание кода), используйте deepseek/deepseek-v3.2 или anthropic/claude-sonnet-4.5. Для простых чатов подойдет openai/gpt-5-nano.

        На этой странице 
* Установка
* Конфигурация (~/.openclaw/openclaw.json)
* Проверка подключения
* Как общаться с ботом?
* Запуск как фоновый сервис (systemd)
* Рекомендуемые модели для OpenClaw
* Решение возможных проблем

  
