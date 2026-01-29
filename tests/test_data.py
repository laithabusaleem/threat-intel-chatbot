import pytest
from src.threat_intel_data import create_threat_intel_documents


def test_threat_intel_corpus_loaded():
    """Test that threat intelligence corpus loads correctly."""
    documents = create_threat_intel_documents()
    assert len(documents) == 10
    assert all(doc.page_content for doc in documents)
    assert all(doc.metadata.get("title") for doc in documents)


def test_document_metadata():
    """Test document metadata structure."""
    documents = create_threat_intel_documents()
    for idx, doc in enumerate(documents):
        assert "title" in doc.metadata
        assert "doc_id" in doc.metadata
        assert doc.metadata["doc_id"] == idx


def test_mirai_document_content():
    """Test specific content in Mirai document."""
    documents = create_threat_intel_documents()
    mirai_doc = next(
        (d for d in documents if "Mirai" in d.metadata["title"]), None
    )
    assert mirai_doc is not None
    assert "IoT" in mirai_doc.page_content
    assert "DDoS" in mirai_doc.page_content


def test_apt28_document_content():
    """Test specific content in APT28 document."""
    documents = create_threat_intel_documents()
    apt28_doc = next((d for d in documents if "APT28" in d.metadata["title"]), None)
    assert apt28_doc is not None
    assert "spear-phishing" in apt28_doc.page_content
    assert "X-Agent" in apt28_doc.page_content
