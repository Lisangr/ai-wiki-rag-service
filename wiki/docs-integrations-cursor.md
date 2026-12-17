---
id: "DOCS-INTEGRATIONS_CURSOR"
title: "Cursor"
url: "https://docs.vsellm.ru/integrations/cursor/"
category: "API Reference & Guides"
description: "Как подключить Cursor к API VseLLM."
tags: ["docs", "integrations-cursor", "vsellm"]
updated_at: "2026-12-17"
---

  

NaN Cursor

  

Cursor: самый популярный AI-редактор кода. Подключив его к VseLLM, вы получаете доступ к моделям уровня Pro (Claude 4.5 Sonnet, GPT-5) без ежемесячной подписки, оплачивая только то, что используете.

  💡  Экономия: Вместо $20/мес за Cursor Pro, вы можете использовать API ключ VseLLM и платить по факту использования токенов.     1  

NaN Откройте Settings

 

В правом верхнем углу Cursor нажмите на иконку шестеренки ⚙️ (Settings) или используйте комбинацию клавиш Ctrl + Shift + J.

    2  

NaN Выберите вкладку Models

 

В меню настроек перейдите в раздел Models.

    3  

NaN Активируйте OpenAI Compatible

 

Найдите секцию "OpenAI API Key" (иногда она скрыта под "Override OpenAI Base URL").

 
* Base URL: https://api.vsellm.ru/v1
* API Key: введите ваш ключ VseLLM (начинается на sk-...)

  ⚠️ Не забудьте нажать кнопку Verify или Save после ввода ключа.     4  

NaN Добавьте модели

 

Cursor по умолчанию может не видеть все модели. В разделе "Model Names" нажмите + Add model и вручную добавьте:

 
* openai/gpt-5
* anthropic/claude-sonnet-4.5
* google/gemini-3.1-pro-preview

 

Затем отключите стандартные модели Cursor (gpt-4, gpt-3.5) переключателями, чтобы убедиться, что используются именно ваши настроенные модели.

    

NaN Частые проблемы

   Cursor пишет "Invalid API Key"       

Убедитесь, что вы вставили ключ именно в поле для OpenAI API Key, а не Anthropic или Azure.

      Не работает Tab-автодополнение       

Функция Tab (Copilot++) в Cursor работает на их собственных серверах и требует подписки Pro. VseLLM обеспечивает работу Чата (Ctrl+L) и Composer (Ctrl+I).

        На этой странице 
* Откройте Settings
* Выберите вкладку Models
* Активируйте OpenAI Compatible
* Добавьте модели
* Частые проблемы

  
