# Руководство по ведению базы знаний (Docs-as-Code)

Все знания проекта хранятся в виде Markdown-документов в каталоге `wiki/`.

## 1. Схема метаданных (Frontmatter)

Каждый `.md` файл обязан начинаться с YAML-блока метаданных:

```yaml
---
id: "WIKI-TOPIC-001"            # Уникальный буквенно-цифровой идентификатор
title: "Название раздела"       # Человекочитаемый заголовок
url: "https://vsellm.ru/docs/..." # Ссылка на внешний первоисточник
category: "API Reference"       # Категория (API Reference, Billing, Integration Guide)
description: "Краткое саммари до 2 предложений для каталога _index.md"
tags: ["streaming", "usage"]    # Ключевые слова для ускорения поиска
updated_at: "YYYY-MM-DD"        # Дата последней ревизии
---
```

## 2. Локальная проверка перед коммитом

Перед созданием Pull Request обязательно выполните:

```bash
# 1. Собрать сводный каталог _index.md
python scripts/build_index.py

# 2. Убедиться, что проверка CI пройдет успешно
python scripts/build_index.py --check
```

CI автоматически отклонит Pull Request, если `_index.md` рассинхронизирован или отсутствуют обязательные поля.
