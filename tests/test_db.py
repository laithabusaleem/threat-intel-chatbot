import os
import pickle

import pytest
from langchain_core.documents import Document
from langchain_core.embeddings import DeterministicFakeEmbedding

from src.db import DOCS_FILE, VectorStore
from src.threat_intel_data import create_threat_intel_documents


@pytest.fixture
def make_store(tmp_path):
    """Build stores on a temporary index with offline embeddings."""

    def _make():
        return VectorStore(
            embeddings=DeterministicFakeEmbedding(size=32),
            index_path=tmp_path / "index",
        )

    return _make


def test_save_and_reload_round_trip(make_store):
    docs = create_threat_intel_documents()
    make_store().initialize(docs)

    # The fake embedding is a hash of the text, so an exact match ranks first.
    result = make_store().retrieve(docs[3].page_content, k=2)

    assert len(result) == 2
    assert result[0].page_content == docs[3].page_content
    assert result[0].metadata == docs[3].metadata


def test_added_documents_survive_reload(make_store):
    make_store().initialize(create_threat_intel_documents())
    make_store().add_documents([Document(page_content="new", metadata={"title": "N"})])

    result = make_store().retrieve("new", k=1)
    assert result[0].metadata["title"] == "N"


def test_load_without_index_names_the_command(make_store):
    with pytest.raises(FileNotFoundError, match="src.init_db"):
        make_store().load()


def test_load_never_unpickles(make_store, tmp_path):
    """A planted LangChain-style index.pkl must not execute."""
    marker = tmp_path / "executed"

    class Payload:
        def __reduce__(self):
            return (os.mkdir, (str(marker),))

    make_store().initialize(create_threat_intel_documents())
    index_dir = tmp_path / "index"
    (index_dir / "index.pkl").write_bytes(pickle.dumps(Payload()))

    make_store().load()
    assert not marker.exists()

    # Same when only the old pickle format is present.
    (index_dir / DOCS_FILE).unlink()
    with pytest.raises(FileNotFoundError):
        make_store().load()
    assert not marker.exists()


def test_mismatched_documents_are_rejected(make_store, tmp_path):
    make_store().initialize(create_threat_intel_documents())
    (tmp_path / "index" / DOCS_FILE).write_text("[]", encoding="utf-8")
    with pytest.raises(ValueError, match="inconsistent"):
        make_store().load()
