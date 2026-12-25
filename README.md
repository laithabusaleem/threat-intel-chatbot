# Threat Intelligence Chatbot

A small command-line RAG (retrieval-augmented generation) demo. It embeds ten short
threat-intelligence articles, finds the three closest to your question and asks an OpenAI
model to answer from them.

## What it is, and is not

- The knowledge base is **ten hand-written summaries** in `src/threat_intel_data.py`
  (Mirai, APT28, APT29, Cobalt Strike, Emotet, Kerberoasting and similar). There is no
  live feed, and the articles are not sourced or kept up to date.
- If the articles do not cover a question, the model answers from its own knowledge,
  which can be wrong. Verify anything you act on.
- Each question is independent: there is no chat history.
- It is a learning project, not a production threat-intelligence tool.

## Setup

Requires Python 3.10+ and an OpenAI API key. Building the index and every question make
paid API calls.

```bash
git clone https://github.com/laithabusaleem/threat-intel-chatbot.git
cd threat-intel-chatbot
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # then add your OPENAI_API_KEY

python -m src.init_db     # build the index once
python -m src.chat        # ask questions; "quit" to leave
```

The index is saved in `.faiss_index/` and reused between runs. Rebuild it after changing
the articles or `EMBEDDING_MODEL`.

## How it works

```
question -> OpenAI embedding -> FAISS top 3 -> prompt -> OpenAI chat model -> terminal
```

- `src/db.py`: FAISS index, with documents saved as JSON
- `src/chain.py`: prompt and model call
- `src/chat.py`: command-line loop
- `src/init_db.py`: builds the index

## Security notes

- Documents are stored as JSON, not pickle, so opening an index does not unpickle
  anything. The FAISS file itself is still parsed by native code: only load an index you
  built or trust.
- Retrieved text is sent as JSON data, separate from the instructions, and the model is
  told not to follow instructions inside it. This reduces prompt injection. It does not
  prevent it, so treat answers based on untrusted documents with care.
- Control characters are removed from output, so text cannot send terminal escape codes.
- Your questions and the retrieved articles are sent to OpenAI.

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

Tests are offline: embeddings and the model are stubbed.
