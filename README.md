# Local RAG + RAGAS Evaluation (Teaching Project)

A small, beginner-friendly **Retrieval-Augmented Generation (RAG)** application whose main teaching goal is **RAG evaluation with RAGAS**.

Pedagogical principle:

> Simple RAG implementation + strong evaluation module

This is intentionally **not** a production RAG platform.

---

## 1. Project Objective

Students will learn to:

1. Understand a basic end-to-end RAG pipeline
2. Interact with the RAG app through a simple Streamlit UI
3. See what can go wrong in retrieval and generation
4. Evaluate the RAG system with **RAGAS**
5. Interpret RAGAS metrics and connect them to failure modes

---

## 2. Architecture

### RAG pipeline

```text
Documents (data/)
      ↓
Loader (loader.py)
      ↓
Chunking (RecursiveCharacterTextSplitter)
      ↓
Embeddings (OpenAI text-embedding-3-small)
      ↓
Local Vector Store (Chroma)
      ↓
Retriever (top-k chunks)
      ↓
LLM (gpt-4o-mini)
      ↓
Answer
```

### Evaluation pipeline

```text
Evaluation Questions (evaluation_dataset.py)
      ↓
Run each question through RAG
      ↓
Question + Retrieved Context + Answer + Ground Truth
      ↓
RAGAS
      ↓
Faithfulness / Answer Relevancy / Context Precision / Context Recall
      ↓
Results (console + evaluation_results.csv)
```

### Retrieval vs generation failures

```text
Retrieval problems                  Generation problems
-------------------                 --------------------
Wrong / missing chunks              Answer ignores context
                                    Answer is off-topic
                                    Answer invents facts

Related metrics:                    Related metrics:
- Context Precision                 - Faithfulness
- Context Recall                    - Answer Relevancy
```

---

## 3. Project Structure

```text
project_root/
├── data/                     # Knowledge-base documents
├── app.py                    # Streamlit UI
├── rag.py                    # Simple RAG pipeline
├── loader.py                 # Document loading
├── evaluate.py               # RAGAS evaluation script
├── evaluation_dataset.py     # 20–30 questions + ground truth
├── create_sample_office_docs.py
├── requirements.txt
├── .env.example
├── .env
└── README.md
```

---

## 4. Installation

### Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Optional: create sample PDF/DOCX files

The repo already includes `.txt` handbook documents. To also generate sample `.pdf` / `.docx` files for the loader demo:

```bash
python create_sample_office_docs.py
```

---

## 5. Environment Setup

1. Copy the example env file if needed:

```bash
copy .env.example .env
```

2. Open `.env` and add your OpenAI API key:

```text
OPENAI_API_KEY=sk-your-key-here
```

Only an OpenAI API key is required. The RAG pipeline and RAGAS judge both use OpenAI models.

---

## 6. Add Documents

Place files in the `data/` folder.

Supported formats:

| Extension | Loader |
|-----------|--------|
| `.txt`    | TextLoader |
| `.pdf`    | PyPDFLoader |
| `.docx`   | Docx2txtLoader |
| `.doc`    | Best-effort fallback (prefer converting to `.docx`) |

The included sample domain is a fictional company handbook for **NovaTech Solutions** (leave, benefits, remote work, security, travel, code of conduct).

**If you replace the documents**, also update `evaluation_dataset.py` so the questions and ground-truth answers match the new knowledge base.

---

## 7. Run the Application

```bash
streamlit run app.py
```

In the UI you can:

- Ask a question
- See the generated answer
- Inspect retrieved context chunks
- Optionally change retriever `k`

---

## 8. Run Evaluation

```bash
python evaluate.py
```

What the script does:

1. Loads evaluation questions from `evaluation_dataset.py`
2. Runs each question through the RAG pipeline
3. Collects question, retrieved contexts, answer, and ground truth
4. Builds a RAGAS `EvaluationDataset`
5. Scores with Faithfulness, Response Relevancy, Context Precision, and Context Recall
6. Prints overall + per-question results
7. Saves `evaluation_results.csv`

---

## 9. RAGAS Metrics (Beginner Guide)

| Metric | Plain-language question | Diagnoses |
|--------|-------------------------|-----------|
| **Faithfulness** | Does the answer stay true to the retrieved context? | Hallucination / unsupported claims |
| **Answer Relevancy** (`ResponseRelevancy`) | Does the answer actually address the question? | Off-topic or incomplete answers |
| **Context Precision** | Are the useful retrieved chunks ranked near the top? | Noisy retrieval / weak ranking |
| **Context Recall** | Did retrieval find the information needed for the ground-truth answer? | Missing evidence |

Scores are typically between **0 and 1**. Higher is better.

---

## 10. How to Interpret Results

| Pattern | Likely issue | What to try |
|---------|--------------|-------------|
| Low Faithfulness, solid retrieval scores | Generation problem | Tighten the prompt: answer only from context |
| High Faithfulness, low Context Recall | Retrieval miss | Increase `k`, improve chunking, or improve documents |
| Low Context Precision | Too much noise retrieved | Lower `k`, improve chunk boundaries |
| Low Answer Relevancy | Grounded but off-topic | Improve prompt clarity / question handling |
| Unanswerable questions answered confidently | Hallucination risk | Check Faithfulness and whether the model admits missing info |

Classroom experiment:

1. Open `rag.py`
2. Change `RETRIEVE_K = 3` to `RETRIEVE_K = 1`
3. Delete `chroma_db/` if you want a clean rebuild (optional for k-only changes)
4. Re-run `python evaluate.py`
5. Compare Context Recall / Precision before and after

---

## 11. Suggested Teaching Flow

```text
1. Understand basic RAG
2. Inspect data/ documents
3. Walk through loader.py → rag.py (20–30 minutes)
4. Run the chatbot (streamlit run app.py)
5. Inspect retrieved context for a few questions
6. Introduce evaluation and why "it looks good" is not enough
7. Introduce RAGAS metrics
8. Run python evaluate.py
9. Interpret overall + per-question scores
10. Inspect poor-performing / unanswerable questions
11. Change retrieval settings (k)
12. Re-run evaluation and compare
```

---

## 12. Notes for Instructors

- Keep the RAG code small on purpose. Spend most of class on evaluation.
- The evaluation dataset is tied to the NovaTech sample docs.
- RAGAS makes additional LLM calls, so evaluation costs money and takes time.
- Current implementation targets **RAGAS 0.2–0.4** APIs:
  - `EvaluationDataset.from_list(...)`
  - `evaluate(...)`
  - metrics: `Faithfulness`, `ResponseRelevancy`, `LLMContextPrecisionWithReference`, `LLMContextRecall`
- `requirements.txt` pins **LangChain 0.3.x** and `langchain-community<0.4` because RAGAS 0.4.3 still imports VertexAI helpers from `langchain_community`, which were removed in community 0.4+. This keeps student installs reliable.
- You may see deprecation warnings that metrics should move to `ragas.metrics.collections` in a future RAGAS 1.0 release. The `evaluate()` workflow used here remains the clearest teaching path on 0.4.x.
