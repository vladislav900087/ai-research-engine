from pydantic import BaseModel

class DocumentChunk(BaseModel):
    text: str
    source: str
    chunk_index: int