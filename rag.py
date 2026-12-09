"""
Simple local RAG pipeline for teaching.

Conceptual flow:
    Documents → Chunks → Embeddings → Local Vector Store → Retriever → LLM → Answer

Keep this file intentionally small so an instructor can explain it in ~20–30 minutes.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from loader import load_documents

# Load OPENAI_API_KEY from .env
load_dotenv()

# --- Teaching-friendly defaults (easy to change for classroom experiments) ---
CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
RETRIEVE_K = 3  # try changing this to 1 and re-run evaluate.py
EMBEDDING_MODEL = "text-embedding-3-small"
CHAT_MODEL = "gpt-4o-mini"

# Local FAISS index directory
FAISS_DIR = Path(__file__).parent / "faiss_db"


RAG_PROMPT = ChatPromptTemplate.from_template(
    """You are a question-answering assistant for NovaTech Solutions employees.
Answer the user's question using ONLY the provided context.
If the answer cannot be found in the context, say that you do not have enough information.

Context:
{context}

Question: {question}

Answer:"""
)


def split_documents(documents: list[Document]) -> list[Document]:
    """Split documents into overlapping chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

    chunks = splitter.split_documents(documents)

    print(
        f"Split into {len(chunks)} chunks "
        f"(chunk_size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP})"
    )

    return chunks


def get_embeddings() -> OpenAIEmbeddings:
    """Create the OpenAI embedding model."""
    return OpenAIEmbeddings(model=EMBEDDING_MODEL)


def build_vector_store(force_rebuild: bool = False) -> FAISS:
    """
    Create or load the local FAISS vector store.

    - If faiss_db already exists and force_rebuild is False → load it
    - Otherwise → load documents, chunk, embed, and build the FAISS index
    """

    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError(
            "OPENAI_API_KEY is missing. Add it to your .env file and try again."
        )

    embeddings = get_embeddings()

    index_file = FAISS_DIR / "index.faiss"
    metadata_file = FAISS_DIR / "index.pkl"

    # Reuse an existing local FAISS index when possible
    if (
        FAISS_DIR.exists()
        and index_file.exists()
        and metadata_file.exists()
        and not force_rebuild
    ):
        print(f"Loading existing FAISS vector store from {FAISS_DIR}")

        return FAISS.load_local(
            str(FAISS_DIR),
            embeddings,
            allow_dangerous_deserialization=True,
        )

    print("Building FAISS vector store from documents in data/ ...")

    documents = load_documents()
    chunks = split_documents(documents)

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings,
    )

    FAISS_DIR.mkdir(parents=True, exist_ok=True)

    vector_store.save_local(str(FAISS_DIR))

    print(f"Saved FAISS vector store to {FAISS_DIR}")

    return vector_store


def get_retriever(
    vector_store: FAISS | None = None,
    k: int = RETRIEVE_K,
):
    """Create a simple similarity retriever."""

    if vector_store is None:
        vector_store = build_vector_store()

    return vector_store.as_retriever(
        search_kwargs={"k": k}
    )


def format_docs(docs: list[Document]) -> str:
    """Join retrieved chunks into one context string for the prompt."""

    return "\n\n---\n\n".join(
        doc.page_content for doc in docs
    )


def ask(question: str, k: int = RETRIEVE_K) -> dict:
    """
    Run one RAG query.

    Returns a dict that is useful for both the UI and RAGAS evaluation:
      {
        "question": str,
        "answer": str,
        "contexts": list[str],
        "source_documents": list[Document],
      }
    """

    retriever = get_retriever(k=k)

    llm = ChatOpenAI(
        model=CHAT_MODEL,
        temperature=0,
    )

    # 1) Retrieve relevant chunks
    source_documents = retriever.invoke(question)

    contexts = [
        doc.page_content
        for doc in source_documents
    ]

    # 2) Build prompt with retrieved context
    prompt_value = RAG_PROMPT.invoke(
        {
            "context": format_docs(source_documents),
            "question": question,
        }
    )

    # 3) Generate answer
    response = llm.invoke(prompt_value)

    answer = response.content

    return {
        "question": question,
        "answer": answer,
        "contexts": contexts,
        "source_documents": source_documents,
    }


if __name__ == "__main__":
    # Quick manual check: python rag.py

    result = ask(
        "How many PTO days do full-time employees get?"
    )

    print("\nAnswer:", result["answer"])

    print("\nRetrieved contexts:")

    for i, ctx in enumerate(
        result["contexts"],
        start=1,
    ):
        print(
            f"\n[{i}] {ctx[:250]}..."
        )