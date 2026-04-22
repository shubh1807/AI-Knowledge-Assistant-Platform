import uuid
from sqlalchemy import Column, String, Integer, DateTime, func
from app.core.database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    filename = Column(String, nullable=False)
    owner_id = Column(String, nullable=False, index=True)
    chunk_count = Column(Integer, default=0)
    status = Column(String, default="processed")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
