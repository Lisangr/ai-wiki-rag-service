from scripts.ingest_pgvector import split_markdown_into_chunks


def test_chunker_respects_headings():
    sample_md = """
## Введение в API
Здесь общий текст документации.

### Код авторизации
Передавайте Bearer токен в заголовке Authorization.

### Коды возврата
200 OK, 401 Unauthorized.
"""
    meta = {
        "id": "TEST-001",
        "category": "Testing",
        "title": "Тестовый документ",
        "tags": ["test", "api"]
    }
    
    chunks = split_markdown_into_chunks(sample_md, meta)
    assert len(chunks) == 3, f"Ожидалось 3 чанка, получено {len(chunks)}"
    
    first_chunk = chunks[0]["content"]
    assert "[TEST-001]" in first_chunk
    assert "Testing > Тестовый документ" in first_chunk
    assert "Введение в API" in first_chunk
