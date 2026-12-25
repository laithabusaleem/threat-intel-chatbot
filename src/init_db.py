from src.db import VectorStore
from src.threat_intel_data import create_threat_intel_documents


def main():
    """Initialize FAISS vector store with threat intelligence data."""
    print("Initializing threat intelligence vector store...")

    documents = create_threat_intel_documents()
    print(f"Loaded {len(documents)} threat intelligence documents.")

    store = VectorStore()
    store.initialize(documents)

    print("Vector store ready. You can now run: python -m src.chat")


if __name__ == "__main__":
    main()
