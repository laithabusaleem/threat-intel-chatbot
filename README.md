# Threat Intelligence Chatbot

A RAG-based chat system for cybersecurity threat intelligence queries.

## What It Does

Provides a conversational interface to query threat intelligence data, including malware descriptions, tactics/techniques/procedures (TTPs), threat actor profiles, and vulnerability intelligence. The system retrieves relevant context from a vector database and generates responses using an LLM.

## Cybersecurity Use Case

Security analysts and incident responders can quickly gather context on:
- Malware families and their behaviors
- Threat actor TTPs and campaigns
- Known vulnerabilities and exploits
- Indicator of Compromise (IoC) correlations

Example: "What malware uses DLL injection to evade AV?" → System retrieves matching threat intel and provides annotated response.

## Pipeline Overview

```
User Query
    ↓
Vector Embedding (OpenAI)
    ↓
FAISS Retrieval (top-k context)
    ↓
LangChain Chain (build prompt)
    ↓
OpenAI LLM (streaming response)
    ↓
Display to User (CLI)
```

## Setup & Run

### Requirements
- Python 3.10+
- OpenAI API key

### Installation

```bash
git clone <repo-url>
cd threat-intel-chatbot
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your OpenAI API key
```

### Initialize Vector Database

```bash
python src/init_db.py
```

This loads sample threat intelligence data into the local FAISS index.

### Run Chat

```bash
python src/chat.py
```

Interactive prompt:
```
> What is the Mirai botnet?
[Retrieves context, streams response]

> How do APT28 persist on systems?
[Threat intel analysis]

> Exit with 'quit' or 'exit'
```

## Example Input/Output

**Input:**
```
What are indicators of Cobalt Strike usage?
```

**Output:**
```
Cobalt Strike is a commercial penetration testing framework frequently abused by 
threat actors. Key indicators include:

1. Network Indicators:
   - HTTPS beacons to known C2 servers
   - Consistent JA3 fingerprint for TLS
   - Malleable C2 profiles

2. File Indicators:
   - .exe/.dll payloads with specific exports
   - Beacon DLL reflective loader patterns
   - Custom process injection techniques

3. Behavioral Indicators:
   - Token stealing and credential dumping
   - Lateral movement via SMB named pipes
   - Elevated privilege exploitation attempts

Notable campaigns: FIN7, Wizard Spider, APT29 variants.
```

## Limitations

- FAISS index is in-memory; restarts clear index
- Sample threat intel dataset is simulated and not comprehensive
- No persistent chat history
- No authentication or multi-user support
- Responses limited to model knowledge and retrieved context
- Streaming not available in all terminal environments

## Architecture

- `src/db.py` — FAISS vector store management
- `src/retriever.py` — Context retrieval logic
- `src/chain.py` — LangChain RAG chain
- `src/chat.py` — CLI interface
- `src/init_db.py` — Database initialization script
- `tests/` — Unit and integration tests
