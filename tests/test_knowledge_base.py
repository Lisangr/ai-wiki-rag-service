import pytest
from pathlib import Path
import re

WIKI_DIR = Path(__file__).resolve().parent.parent / "wiki"

def test_wiki_directory_has_files():
    files = list(WIKI_DIR.glob("*.md"))
    assert len(files) > 1, "В папке wiki/ должно быть как минимум несколько .md документов"

def test_index_file_exists():
    index_file = WIKI_DIR / "_index.md"
    assert index_file.exists(), "Файл wiki/_index.md обязан присутствовать"

def test_markdown_frontmatter_integrity():
    required_keys = ["id:", "title:", "url:", "category:", "description:", "tags:", "updated_at:"]
    md_files = [f for f in WIKI_DIR.glob("*.md") if f.name != "_index.md"]
    
    seen_ids = set()
    for f in md_files:
        content = f.read_text(encoding="utf-8")
        assert content.startswith("---"), f"Файл {f.name} не начинается с frontmatter '---'"
        
        for key in required_keys:
            assert key in content, f"Файл {f.name} пропустил метатег '{key}'"
            
        m = re.search(r'id:\s*["\']?([^"\'\n]+)', content)
        assert m, f"Не удалось извлечь id из {f.name}"
        doc_id = m.group(1).strip()
        assert doc_id not in seen_ids, f"Дубликат ID '{doc_id}' в файле {f.name}"
        seen_ids.add(doc_id)