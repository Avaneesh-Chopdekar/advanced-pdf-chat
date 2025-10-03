from inngest import JSON
from pydantic import BaseModel

class RAGChunkAndSrc(BaseModel):
    chunks: list[str]
    source_id: str | JSON | None = None

class RAGUpsertResult(BaseModel):
    ingested: int

class RAGSearchResult(BaseModel):
    contexts: list[str]
    sources: list[str]

class RAGQueryResult(BaseModel):
    answer: str
    sources: list[str]
    num_contexts: int
