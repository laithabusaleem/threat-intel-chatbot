import json
from pathlib import Path
from typing import List, Optional, Tuple

import faiss
import numpy as np
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_openai import OpenAIEmbeddings

from src.config import EMBEDDING_MODEL, FAISS_INDEX_PATH

INDEX_FILE = "index.faiss"
DOCS_FILE = "documents.json"


class VectorStore:
    """FAISS index plus the documents it refers to, in the same order.

    Documents are saved as JSON. LangChain's FAISS wrapper saves them as a pickle,
    and unpickling runs whatever code the file contains.
    """

    def __init__(
        self,
        embeddings: Optional[Embeddings] = None,
        index_path: Optional[Path] = None,
    ):
        self.index_path = Path(index_path or FAISS_INDEX_PATH)
        self.embeddings = embeddings or OpenAIEmbeddings(model=EMBEDDING_MODEL)
        self.index = None
        self.documents: List[Document] = []

    def initialize(self, documents: List[Document]):
        """Create and save FAISS index from documents."""
        self.index = None
        self.documents = []
        self._add(documents)
        self._save()
        print(f"Vector store initialized with {len(documents)} documents.")

    def _add(self, documents: List[Document]):
        vectors = np.array(
            self.embeddings.embed_documents([d.page_content for d in documents]),
            dtype=np.float32,
        )
        if self.index is None:
            self.index = faiss.IndexFlatL2(vectors.shape[1])
        self.index.add(vectors)
        self.documents.extend(documents)

    def _save(self):
        records = [
            {"content": d.page_content, "metadata": d.metadata} for d in self.documents
        ]
        self.index_path.mkdir(parents=True, exist_ok=True)
        (self.index_path / INDEX_FILE).write_bytes(
            faiss.serialize_index(self.index).tobytes()
        )
        (self.index_path / DOCS_FILE).write_text(
            json.dumps(records, ensure_ascii=False), encoding="utf-8"
        )

    def load(self):
        """Load the saved index and documents."""
        index_file = self.index_path / INDEX_FILE
        docs_file = self.index_path / DOCS_FILE
        if not index_file.exists() or not docs_file.exists():
            raise FileNotFoundError(
                f"No index found in {self.index_path}. Run: python -m src.init_db"
            )

        records = json.loads(docs_file.read_text(encoding="utf-8"))
        index = faiss.deserialize_index(
            np.frombuffer(index_file.read_bytes(), dtype=np.uint8)
        )
        if index.ntotal != len(records):
            raise ValueError(
                f"Index in {self.index_path} is inconsistent "
                f"({index.ntotal} vectors, {len(records)} documents). Rebuild it."
            )
        self.index = index
        self.documents = [
            Document(page_content=r["content"], metadata=r["metadata"]) for r in records
        ]

    def add_documents(self, documents: List[Document]):
        """Add documents to existing store."""
        if self.index is None:
            self.load()
        self._add(documents)
        self._save()

    def retrieve(self, query: str, k: int = 3) -> List[Document]:
        """Retrieve top-k documents similar to query."""
        return [doc for doc, _ in self.retrieve_with_scores(query, k=k)]

    def retrieve_with_scores(
        self, query: str, k: int = 3
    ) -> List[Tuple[Document, float]]:
        """Retrieve documents with L2 distances (lower is closer)."""
        if self.index is None:
            self.load()
        vector = np.array([self.embeddings.embed_query(query)], dtype=np.float32)
        distances, positions = self.index.search(vector, k)
        return [
            (self.documents[position], float(distance))
            for distance, position in zip(distances[0], positions[0])
            if position != -1
        ]
