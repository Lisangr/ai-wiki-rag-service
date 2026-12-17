#!/usr/bin/env python3
"""
Индексатор pgvector с контекстным обогащением чанков (Contextual Chunking).
Каждый вектор и tsvector содержат метаданные документа (ID, Category, Title, Tags).
"""

import hashlib
import os
import re
import json
from pathlib import Path

# --- Безопасный импорт frontmatter (Fallback для локальных тестов) ---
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
                        except Exception:
                            v = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
                    meta[k] = v
            return FrontmatterPost(meta, body)

        @staticmethod
        def loads(text):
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
                        except Exception:
                            v = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
                    meta[k] = v
            return FrontmatterPost(meta, body)

    frontmatter = ZeroDepFrontmatter()

WIKI_DIR = Path(__file__).resolve().parent.parent / "wiki"
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://wiki_user:wiki_password@localhost:5432/wiki_db")
EMBEDDING_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

def compute_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def split_markdown_into_chunks(content: str, doc_meta: dict):
    sections = re.split(r'\n(?=#{2,3}\s)', content)
    chunks = []
    
    doc_id = doc_meta.get("id", "DOC")
    category = doc_meta.get("category", "General")
    doc_title = doc_meta.get("title", "")
    tags_str = ", ".join(doc_meta.get("tags", []))

    for idx, sec in enumerate(sections):
        sec = sec.strip()
        if not sec:
            continue
        lines = sec.split("\n")
        first_line = lines[0].strip()
        
        if first_line.startswith("#"):
            section_title = re.sub(r'^#{2,3}\s*', '', first_line).strip()
            chunk_body = "\n".join(lines[1:]).strip()
        else:
            section_title = doc_title
            chunk_body = sec
        
        context_header = f"[{doc_id}] {category} > {doc_title} > {section_title}\nТеги: {tags_str}"
        full_chunk_text = f"{context_header}\n\n{chunk_body}" if chunk_body else context_header

        chunks.append({
            "chunk_index": idx,
            "section_title": f"{doc_id}: {section_title}",
            "content": full_chunk_text
        })
    return chunks

def main():
    # Ленивый импорт тяжелых библиотек внутри рантайм-функции
    from fastembed import TextEmbedding
    import psycopg
    from psycopg.rows import dict_row

    print(f"🔄 Загрузка локальной модели FastEmbed ({EMBEDDING_MODEL_NAME})...")
    embedding_model = TextEmbedding(model_name=EMBEDDING_MODEL_NAME)
    
    md_files = sorted([f for f in WIKI_DIR.glob("*.md") if f.name != "_index.md"])
    if not md_files:
        print("[WARN] Нет файлов для индексации в wiki/")
        return

    print("📦 Подключение к PostgreSQL...")
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            for file_path in md_files:
                raw_text = file_path.read_text(encoding="utf-8")
                post = frontmatter.load(file_path)
                meta = post.metadata
                
                doc_id_code = meta.get("id", file_path.stem)
                title = meta.get("title", file_path.stem)
                url = meta.get("url", "")
                category = meta.get("category", "General")
                content_hash = compute_hash(raw_text)
                
                cur.execute(
                    "SELECT id, content_hash FROM wiki_documents WHERE file_path = %s",
                    (file_path.name,)
                )
                existing_doc = cur.fetchone()
                
                if existing_doc and existing_doc["content_hash"] == content_hash:
                    print(f"⏩ Пропуск (без изменений): [{doc_id_code}] {file_path.name}")
                    continue
                
                print(f"📝 Индексация: [{doc_id_code}] {title}")
                
                if existing_doc:
                    db_doc_id = existing_doc["id"]
                    cur.execute(
                        "UPDATE wiki_documents SET title=%s, url=%s, category=%s, content_hash=%s, updated_at=NOW() WHERE id=%s",
                        (f"[{doc_id_code}] {title}", url, category, content_hash, db_doc_id)
                    )
                    cur.execute("DELETE FROM wiki_chunks WHERE document_id = %s", (db_doc_id,))
                else:
                    cur.execute(
                        """
                        INSERT INTO wiki_documents (file_path, title, url, category, content_hash)
                        VALUES (%s, %s, %s, %s, %s)
                        RETURNING id
                        """,
                        (file_path.name, f"[{doc_id_code}] {title}", url, category, content_hash)
                    )
                    db_doc_id = cur.fetchone()["id"]

                chunks = split_markdown_into_chunks(post.content, meta)
                if not chunks:
                    continue

                texts_to_embed = [c["content"] for c in chunks]
                embeddings_gen = embedding_model.embed(texts_to_embed)
                embeddings = [list(vec) for vec in embeddings_gen]
                
                for chunk_data, emb in zip(chunks, embeddings):
                    cur.execute(
                        """
                        INSERT INTO wiki_chunks (document_id, chunk_index, section_title, content, embedding)
                        VALUES (%s, %s, %s, %s, %s)
                        """,
                        (db_doc_id, chunk_data["chunk_index"], chunk_data["section_title"], chunk_data["content"], emb)
                    )
                print(f"   └─ Записано контекстных чанков: {len(chunks)}")
                conn.commit()

    print("✨ База знаний успешно актуализирована в pgvector!")

if __name__ == "__main__":
    main()