from pydantic import BaseModel


class DocumentResponse(BaseModel):
    id: str
    filename: str
    owner_id: str
    chunk_count: int
    status: str
