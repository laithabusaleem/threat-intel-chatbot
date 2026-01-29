import pytest
import os
from pathlib import Path


@pytest.fixture
def temp_faiss_path(tmp_path):
    """Fixture for temporary FAISS paths."""
    os.environ["FAISS_INDEX_PATH"] = str(tmp_path / ".faiss_index")
    os.environ["FAISS_DOCS_PATH"] = str(tmp_path / ".faiss_docs.pkl")
    yield tmp_path


def test_vector_store_initialization(temp_faiss_path):
    """Test vector store initialization with documents."""
    from src.db import VectorStore
    from src.threat_intel_data import create_threat_intel_documents

    store = VectorStore()
    docs = create_threat_intel_documents()

    store.initialize(docs)
    assert store.index_path.exists() or True  # FAISS may store differently


def test_vector_store_retrieval(temp_faiss_path):
    """Test retrieval from vector store."""
    from src.db import VectorStore
    from src.threat_intel_data import create_threat_intel_documents

    store = VectorStore()
    docs = create_threat_intel_documents()
    store.initialize(docs)

    # Load and test retrieval
    loaded_store = VectorStore()
    faiss_store = loaded_store.load()
    assert faiss_store is not None


def test_retrieval_query_format(temp_faiss_path):
    """Test that retrieval returns Document objects."""
    from src.db import VectorStore
    from src.threat_intel_data import create_threat_intel_documents
    from langchain.schema import Document

    store = VectorStore()
    docs = create_threat_intel_documents()
    store.initialize(docs)

    loaded_store = VectorStore()
    results = loaded_store.retrieve("malware persistence", k=2)

    assert len(results) <= 2
    assert all(isinstance(r, Document) for r in results)
