CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Таблица документов (источник истины - markdown-файлы в Git)
CREATE TABLE IF NOT EXISTS wiki_documents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    file_path VARCHAR(255) UNIQUE NOT NULL,
    title VARCHAR(255) NOT NULL,
    url VARCHAR(500) NOT NULL,
    category VARCHAR(100) NOT NULL,
    content_hash VARCHAR(64) NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Таблица смысловых чанков документации
CREATE TABLE IF NOT EXISTS wiki_chunks (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_id UUID NOT NULL REFERENCES wiki_documents(id) ON DELETE CASCADE,
    chunk_index INT NOT NULL,
    section_title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    embedding vector(384), -- sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 размерность 384
    tsv tsvector GENERATED ALWAYS AS (
        setweight(to_tsvector('russian', coalesce(section_title, '')), 'A') ||
        setweight(to_tsvector('russian', coalesce(content, '')), 'B') ||
        setweight(to_tsvector('english', coalesce(section_title, '')), 'A') ||
        setweight(to_tsvector('english', coalesce(content, '')), 'B')
    ) STORED,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Индекс HNSW для быстрого векторного поиска (косинусное расстояние)
CREATE INDEX IF NOT EXISTS idx_wiki_chunks_embedding_hnsw 
ON wiki_chunks USING hnsw (embedding vector_cosine_ops)
WITH (m = 16, ef_construction = 64);

-- Индекс GIN для полнотекстового морфологического поиска (Russian + English)
CREATE INDEX IF NOT EXISTS idx_wiki_chunks_tsv_gin 
ON wiki_chunks USING gin (tsv);

-- Внешний ключ для каскадных обновлений
CREATE INDEX IF NOT EXISTS idx_wiki_chunks_document_id 
ON wiki_chunks(document_id);
