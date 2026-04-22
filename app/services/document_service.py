import uuid

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.document import Document
from app.rag.chunker import chunk_documents
from app.rag.parser import parse_file
from app.rag.store import store_chunks


def upload_document(file: UploadFile, owner_id: str, db: Session) -> Document:
    """Parse, chunk, embed, and store a document; persist metadata record to DB."""
    file_bytes = file.file.read()
    doc_id = str(uuid.uuid4())

    raw_docs = parse_file(file_bytes, file.filename)

    chunks = chunk_documents(raw_docs)

    for chunk in chunks:
        chunk.metadata.update({"document_id": doc_id, "user_id": owner_id})

    chunk_ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
    store_chunks(chunks, chunk_ids)

    record = Document(
        id=doc_id,
        filename=file.filename,
        owner_id=owner_id,
        chunk_count=len(chunks),
        status="processed",
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record
