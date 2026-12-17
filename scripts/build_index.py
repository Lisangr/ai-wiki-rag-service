#!/usr/bin/env python3
"""
Скрипт валидации, авто-исправления (--fix) и сборки каталога wiki/_index.md.
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

# Windows-консоль может быть не UTF-8 — иначе эмодзи в выводе роняют скрипт
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

try:
    import frontmatter
except ImportError:
    class FrontmatterPost:
        def __init__(self, metadata, content):
            self.metadata = metadata
            self.content = content

    class ZeroDepFrontmatter:
        @staticmethod
        def load(file_path):
            text = Path(file_path).read_text(encoding="utf-8")
            m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
            if not m:
                return FrontmatterPost({}, text)
            
            yaml_block, body = m.group(1), m.group(2)
            meta = {}
            for line in yaml_block.splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if ":" in line:
                    k, v = line.split(":", 1)
                    k = k.strip()
                    v = v.strip()
                    if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
                        v = v[1:-1]
                    elif v.startswith("[") and v.endswith("]"):
                        try:
                            v = json.loads(v)
                        except ValueError:
                            v = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
                    meta[k] = v
            return FrontmatterPost(meta, body)

    frontmatter = ZeroDepFrontmatter()

WIKI_DIR = Path(__file__).resolve().parent.parent / "wiki"
INDEX_FILE = WIKI_DIR / "_index.md"
REQUIRED_FIELDS = ["id", "title", "url", "category", "description", "tags", "updated_at"]

def generate_index_markdown(documents):
    lines = [
        "# Корпоративный индекс базы знаний (AI Wiki)",
        "",
        "> Автоматически сгенерировано скриптом `scripts/build_index.py`. Не редактируйте вручную.",
        "",
        "| ID | Категория | Документ | Описание | Теги | Дата |",
        "|---|---|---|---|---|---|",
    ]
    for doc in documents:
        tags_str = " ".join([f"`#{t}`" for t in doc["tags"]])
        lines.append(
            f"| `{doc['id']}` | `{doc['category']}` | [{doc['title']}]({doc['filename']}) | {doc['description']} | {tags_str} | {doc['updated_at']} |"
        )
    return "\n".join(lines) + "\n"

def run_process(check_only=False, auto_fix=False):
    errors = []
    seen_ids = set()
    documents = []
    today = datetime.now().strftime("%Y-%m-%d")

    md_files = sorted([f for f in WIKI_DIR.glob("*.md") if f.name != "_index.md"])
    if not md_files:
        print("[ERROR] Не найдено файлов в каталоге wiki/")
        sys.exit(1)

    for file_path in md_files:
        post = frontmatter.load(file_path)
        meta = post.metadata
        modified = False

        if auto_fix:
            if not meta.get("id"):
                meta["id"] = f"DOC-{file_path.stem.upper().replace('-', '_')[:24]}"
                modified = True
            if not meta.get("updated_at") or meta.get("updated_at") == "N/A":
                meta["updated_at"] = today
                modified = True
            if not meta.get("category"):
                meta["category"] = "General"
                modified = True
            if not meta.get("tags") or not isinstance(meta.get("tags"), list):
                meta["tags"] = ["docs", "vsellm"]
                modified = True

            if modified:
                tags_json = json.dumps(meta["tags"], ensure_ascii=False)
                new_file_content = (
                    f"---\n"
                    f'id: "{meta["id"]}"\n'
                    f'title: "{meta.get("title", file_path.stem)}"\n'
                    f'url: "{meta.get("url", "https://vsellm.ru")}"\n'
                    f'category: "{meta["category"]}"\n'
                    f'description: "{str(meta.get("description", "")).replace(chr(34), chr(39))}"\n'
                    f'tags: {tags_json}\n'
                    f'updated_at: "{meta["updated_at"]}"\n'
                    f"---\n\n"
                    f"{post.content.strip()}\n"
                )
                file_path.write_text(new_file_content, encoding="utf-8")
                print(f"  [FIXED] Авто-исправление метаданных: {file_path.name}")

        # Валидация
        for field in REQUIRED_FIELDS:
            if field not in meta or not meta[field]:
                errors.append(f"{file_path.name}: отсутствует обязательное поле '{field}'")

        doc_id = meta.get("id")
        if doc_id:
            if doc_id in seen_ids:
                errors.append(f"{file_path.name}: дубликат ID '{doc_id}'")
            seen_ids.add(doc_id)

        documents.append({
            "id": doc_id or "UNKNOWN",
            "filename": file_path.name,
            "title": meta.get("title", file_path.stem),
            "url": meta.get("url", "#"),
            "category": meta.get("category", "General"),
            "description": str(meta.get("description", "")).strip(),
            "tags": meta.get("tags", []) if isinstance(meta.get("tags"), list) else [],
            "updated_at": str(meta.get("updated_at", "N/A")),
        })

    if errors and not auto_fix:
        print("\n❌ Ошибки валидации базы знаний Docs-as-Code:")
        for err in errors:
            print(f"  - {err}")
        print("\n💡 Подсказка: запустите 'python scripts/build_index.py --fix' для автоматического исправления.")
        sys.exit(1)

    documents.sort(key=lambda x: x["id"])
    new_index_content = generate_index_markdown(documents)

    if check_only:
        if not INDEX_FILE.exists():
            print("❌ Ошибка CI: wiki/_index.md отсутствует. Запустите 'python scripts/build_index.py'")
            sys.exit(1)
        current_content = INDEX_FILE.read_text(encoding="utf-8")
        if current_content != new_index_content:
            print("❌ Ошибка CI: wiki/_index.md рассинхронизирован с файлами!")
            print("👉 Запустите: python scripts/build_index.py и закомитьте результат.")
            sys.exit(1)
        print(f"✅ CI Gate пройден: {len(documents)} документов валидны, индекс актуален.")
    else:
        INDEX_FILE.write_text(new_index_content, encoding="utf-8")
        print(f"✅ Успешно актуализирован реестр {len(documents)} документов в wiki/_index.md.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Сборка и валидация индекса базы знаний")
    parser.add_argument("--check", action="store_true", help="Режим проверки для CI")
    parser.add_argument("--fix", action="store_true", help="Режим авто-исправления структуры файлов")
    args = parser.parse_args()
    run_process(check_only=args.check, auto_fix=args.fix)
