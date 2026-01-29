from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from langchain.chat_models import ChatOpenAI
from src.db import VectorStore
from src.config import LLM_MODEL, MAX_TOKENS, TEMPERATURE, RETRIEVAL_K


class ThreatIntelChain:
    """RAG chain for threat intelligence queries."""

    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=LLM_MODEL,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
        )
        self.vector_store = VectorStore()
        self.vector_store.load()
        self.chain = self._build_chain()

    def _build_chain(self) -> RetrievalQA:
        """Build LangChain RetrievalQA chain."""
        prompt_template = PromptTemplate(
            input_variables=["context", "question"],
            template="""You are a cybersecurity threat intelligence expert. 
Use the provided threat intelligence context to answer the user's security question.
If the context is insufficient, provide analysis based on your knowledge.
Keep responses concise but detailed.

Context:
{context}

Question: {question}

Threat Intelligence Analysis:""",
        )

        retriever = self.vector_store.store.as_retriever(
            search_kwargs={"k": RETRIEVAL_K}
        )

        chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=True,
            chain_type_kwargs={"prompt": prompt_template},
        )
        return chain

    def query(self, question: str) -> dict:
        """Execute query and return result with sources."""
        result = self.chain({"query": question})
        return {
            "answer": result["result"],
            "sources": [
                doc.metadata.get("title", "Unknown")
                for doc in result.get("source_documents", [])
            ],
        }
