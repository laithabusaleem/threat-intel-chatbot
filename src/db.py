import pickle
from pathlib import Path
from typing import List
from langchain.schema import Document
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from src.config import FAISS_INDEX_PATH, FAISS_DOCS_PATH, EMBEDDING_MODEL


class VectorStore:
    """Manages FAISS vector store for threat intelligence documents."""

    def __init__(self):
        self.index_path = FAISS_INDEX_PATH
        self.docs_path = FAISS_DOCS_PATH
        self.embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
        self.store = None

    def initialize(self, documents: List[Document]):
        """Create and save FAISS index from documents."""
        self.store = FAISS.from_documents(documents, self.embeddings)
        self.store.save_local(str(self.index_path))
        print(f"Vector store initialized with {len(documents)} documents.")

    def load(self) -> FAISS:
        """Load existing FAISS index."""
        if not self.index_path.exists():
            raise FileNotFoundError("FAISS index not found. Run init_db.py first.")
        self.store = FAISS.load_local(str(self.index_path), self.embeddings)
        return self.store

    def add_documents(self, documents: List[Document]):
        """Add documents to existing store."""
        if self.store is None:
            self.load()
        self.store.add_documents(documents)
        self.store.save_local(str(self.index_path))

    def retrieve(self, query: str, k: int = 3) -> List[Document]:
        """Retrieve top-k documents similar to query."""
        if self.store is None:
            self.load()
        return self.store.similarity_search(query, k=k)

    def retrieve_with_scores(self, query: str, k: int = 3) -> List[tuple]:
        """Retrieve documents with similarity scores."""
        if self.store is None:
            self.load()
        return self.store.similarity_search_with_score(query, k=k)
