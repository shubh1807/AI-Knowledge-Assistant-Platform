from langchain_chroma import Chroma
from langchain_core.documents import Document

from app.core.config import settings
from app.rag.embedder import get_embeddings

def get_vector_store() -> Chroma:
    return Chroma(
        collection_name=settings.chroma_collection_name,
        embedding_function=get_embeddings(),
        persist_directory=settings.chroma_path,
    )


def store_chunks(chunks: list[Document], ids: list[str]) -> None:
    """Embed and persist chunks into the ChromaDB collection."""
    vs = get_vector_store()
    vs.add_documents(documents=chunks, ids=ids)
