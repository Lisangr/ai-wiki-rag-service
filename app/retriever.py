import os
import asyncpg
from fastembed import TextEmbedding
from typing import List, Dict, Any

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://wiki_user:wiki_password@postgres:5432/wiki_db")
EMBEDDING_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

class HybridRetriever:
    def __init__(self):
        self.model = TextEmbedding(model_name=EMBEDDING_MODEL_NAME)
        self.pool = None

    async def init_pool(self):
        if not self.pool:
            self.pool = await asyncpg.create_pool(DATABASE_URL, min_size=2, max_size=10)

    async def retrieve(
        self, 
        query: str, 
        dense_limit: int = 10, 
        sparse_limit: int = 10, 
        final_k: int = 4, 
        rrf_k: int = 60
    ) -> List[Dict[str, Any]]:
        """
        Гибридный поиск на уровне СУБД:
        1. Векторное ранжирование (HNSW Cosine Distance)
        2. Полнотекстовое морфологическое ранжирование (GIN ts_rank_cd)
        3. Слияние рангов Reciprocal Rank Fusion (RRF)
        """
        await self.init_pool()
        
        query_vector = list(next(self.model.embed([query])))
        query_vector_str = f"[{','.join(map(str, query_vector))}]"

        sql = """
        WITH dense_search AS (
            SELECT 
                c.id, 
                c.document_id, 
                c.section_title, 
                c.content,
                ROW_NUMBER() OVER (ORDER BY c.embedding <=> $1::vector) AS dense_rank
            FROM wiki_chunks c
            ORDER BY c.embedding <=> $1::vector
            LIMIT $2
        ),
        sparse_search AS (
            SELECT 
                c.id, 
                c.document_id, 
                c.section_title, 
                c.content,
                ROW_NUMBER() OVER (
                    ORDER BY ts_rank_cd(
                        c.tsv, 
                        plainto_tsquery('russian', $3) || plainto_tsquery('english', $3)
                    ) DESC
                ) AS sparse_rank
            FROM wiki_chunks c
            WHERE c.tsv @@ (plainto_tsquery('russian', $3) || plainto_tsquery('english', $3))
            ORDER BY sparse_rank
            LIMIT $4
        )
        SELECT 
            COALESCE(d.id, s.id) AS id,
            COALESCE(d.section_title, s.section_title) AS section_title,
            COALESCE(d.content, s.content) AS content,
            doc.title AS doc_title,
            doc.url AS doc_url,
            (
                COALESCE(1.0 / ($5 + d.dense_rank), 0.0) +
                COALESCE(1.0 / ($5 + s.sparse_rank), 0.0)
            ) AS rrf_score
        FROM dense_search d
        FULL OUTER JOIN sparse_search s ON d.id = s.id
        JOIN wiki_documents doc ON doc.id = COALESCE(d.document_id, s.document_id)
        ORDER BY rrf_score DESC
        LIMIT $6;
        """

        async with self.pool.acquire() as conn:
            rows = await conn.fetch(
                sql,
                query_vector_str,
                dense_limit,
                query,
                sparse_limit,
                rrf_k,
                final_k
            )
            return [dict(r) for r in rows]
