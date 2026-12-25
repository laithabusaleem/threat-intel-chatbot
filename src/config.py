import os
from pathlib import Path

from dotenv import load_dotenv

# Base configuration
BASE_DIR = Path(__file__).parent.parent

# Real environment variables win over the .env file.
load_dotenv(BASE_DIR / ".env")

# OPENAI_API_KEY is read from the environment by langchain-openai.

# FAISS index directory (index.faiss + documents.json)
FAISS_INDEX_PATH = Path(os.getenv("FAISS_INDEX_PATH") or BASE_DIR / ".faiss_index")

# Model configuration
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL") or "text-embedding-3-small"
LLM_MODEL = os.getenv("LLM_MODEL") or "gpt-3.5-turbo"
MAX_TOKENS = 500
TEMPERATURE = 0.7

# Retrieval
RETRIEVAL_K = 3
