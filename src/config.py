import os
from pathlib import Path

# Base configuration
BASE_DIR = Path(__file__).parent.parent
SRC_DIR = BASE_DIR / "src"
TESTS_DIR = BASE_DIR / "tests"

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY", "")

# FAISS Index
FAISS_INDEX_PATH = BASE_DIR / ".faiss_index"
FAISS_DOCS_PATH = BASE_DIR / ".faiss_docs.pkl"

# Model Configuration
EMBEDDING_MODEL = "text-embedding-3-small"
LLM_MODEL = "gpt-3.5-turbo"
MAX_TOKENS = 500
TEMPERATURE = 0.7

# Retrieval
RETRIEVAL_K = 3
