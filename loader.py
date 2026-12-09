"""
Simple document loader for the local RAG project.

Teaching flow:
    data/ folder  →  load files  →  LangChain Document objects
"""

from pathlib import Path

from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader, TextLoader
from langchain_core.documents import Document


# Folder that contains the knowledge-base files
DATA_DIR = Path(__file__).parent / "data"

# File types this project supports
SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".doc", ".docx"}


def load_documents(data_dir: Path = DATA_DIR) -> list[Document]:
    """
    Discover supported files in data_dir and load them as LangChain Documents.

    Supported:
      - .txt  → TextLoader
      - .pdf  → PyPDFLoader
      - .docx → Docx2txtLoader
      - .doc  → best-effort fallback (see _load_legacy_doc)
    """
    if not data_dir.exists():
        raise FileNotFoundError(
            f"Data folder not found: {data_dir}\n"
            "Create a 'data/' folder and add .txt, .pdf, .doc, or .docx files."
        )

    documents: list[Document] = []
    files = sorted(data_dir.iterdir()) #this line iterate through all the files in the data
    #directory and sort the files in alphabetical order

    for file_path in files:
        if not file_path.is_file():
            continue

        extension = file_path.suffix.lower()
        if extension not in SUPPORTED_EXTENSIONS:
            print(f"Skipping unsupported file: {file_path.name}")
            continue

        print(f"Loading: {file_path.name}")
        loaded = _load_one_file(file_path)
        documents.extend(loaded)

    if not documents:
        raise ValueError(
            f"No supported documents found in {data_dir}.\n"
            f"Add files with extensions: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )

    print(f"Loaded {len(documents)} document section(s) from {data_dir}")
    return documents


def _load_one_file(file_path: Path) -> list[Document]:
    """Load a single file using the appropriate LangChain loader."""
    extension = file_path.suffix.lower()

    if extension == ".txt":
        loader = TextLoader(str(file_path), encoding="utf-8")
        docs = loader.load()

    elif extension == ".pdf":
        loader = PyPDFLoader(str(file_path))
        docs = loader.load()

    elif extension == ".docx":
        loader = Docx2txtLoader(str(file_path))
        docs = loader.load()

    elif extension == ".doc":
        docs = _load_legacy_doc(file_path)

    else:
        docs = []

    # Make source metadata easy to read during teaching / debugging
    for doc in docs:
        doc.metadata["source"] = file_path.name

    return docs


def _load_legacy_doc(file_path: Path) -> list[Document]:
    """
    Practical fallback for legacy .doc files.

    LangChain does not have a lightweight built-in .doc loader without
    extra system tools. For this teaching project we:
      1) Try optional 'textract' if installed
      2) Otherwise print a clear message recommending conversion to .docx
    """
    try:
        import textract   # type: ignore  # optional dependency

        text = textract.process(str(file_path)).decode("utf-8", errors="ignore")
        return [Document(page_content=text, metadata={"source": file_path.name})]
    except Exception:
        print(
            f"Could not load legacy .doc file: {file_path.name}\n"
            "  Tip for class: convert it to .docx and place it in data/."
        )
        return []


if __name__ == "__main__":
    # Quick manual check: python loader.py
    docs = load_documents()
    for d in docs[:3]:
        print("---")
        print("Source:", d.metadata.get("source"))
        print(d.page_content[:200], "...")