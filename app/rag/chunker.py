from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

_splitter = RecursiveCharacterTextSplitter(chunk_size=512, chunk_overlap=50)


def chunk_documents(docs: list[Document]) -> list[Document]:
    """Split documents into overlapping chunks for embedding."""
    return _splitter.split_documents(docs)
