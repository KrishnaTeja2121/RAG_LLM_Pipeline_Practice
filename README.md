# Local RAG AI Agent for Employee Onboarding

This project is a learning-focused local RAG assistant for employee onboarding.

The assistant reads onboarding documents, chunks them, creates embeddings, stores
them in a local vector database, retrieves relevant chunks for a question, and
uses a local Ollama model to generate an answer.

## What This Demonstrates

- Document loading
- Text chunking with overlap
- Embeddings
- Local vector search with ChromaDB
- Retrieval-augmented generation
- Local LLM inference with Ollama
- Source-aware answers
- Separating document ingestion from chat

## Current Architecture

```text
data/*.txt
   |
   v
document_loader.py
   |
   v
chunker.py
   |
   v
embedder.py
   |
   v
vector_db.py  ---> vector_store/
   |
   v
rag_pipeline.py
   |
   v
main.py
```

## Project Structure

```text
RAG_LLM_Fine_Tuning/
  data/
    employee_handbook.txt
  src/
    document_loader.py
    chunker.py
    embedder.py
    vector_db.py
    rag_pipeline.py
    ingest.py
    main.py
  vector_store/
  requirements.txt
  README.md
```

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

The expected dependencies are:

```text
chromadb
sentence-transformers
ollama
python-dotenv
rich
```

## Ollama Setup

Start Ollama:

```powershell
ollama serve
```

Pull the local model used by the project:

```powershell
ollama pull llama3.2:3b
```

## How To Run

Run ingestion when documents are added or changed:

```powershell
python src\ingest.py
```

Start the terminal chat assistant:

```powershell
python src\main.py
```

Type questions like:

```text
How many paid leaves do I get?
Who do I contact for IT issues?
When are salaries processed?
When do employees become eligible for health insurance?
```

Type `exit` or `quit` to stop the assistant.

## Module Summary

### `document_loader.py`

Loads `.txt` files from the `data/` folder.

Each loaded document includes:

- `text`: the document content
- `metadata`: source filename and path

The metadata is important because it lets the assistant show where retrieved
information came from.

### `chunker.py`

Splits large documents into smaller text chunks.

Current defaults:

- `chunk_size=500`
- `overlap=100`

Overlap helps preserve context when useful information sits near a chunk
boundary.

### `embedder.py`

Uses `sentence-transformers` to convert text into embeddings.

Current model:

```text
all-MiniLM-L6-v2
```

This model creates 384-dimensional vectors and is small enough for local
learning projects.

### `vector_db.py`

Uses ChromaDB as a local persistent vector database.

It supports:

- creating or loading a collection
- resetting the collection before fresh ingestion
- adding chunks, embeddings, and metadata
- searching for the most relevant chunks

The collection is stored under:

```text
vector_store/
```

### `ingest.py`

Runs the offline ingestion process:

```text
documents -> chunks -> embeddings -> ChromaDB
```

This should be run only when the source documents change.

### `rag_pipeline.py`

Handles the query-time RAG flow:

```text
question -> question embedding -> vector search -> prompt -> Ollama answer
```

It retrieves relevant chunks and builds a grounded prompt for the local LLM.

### `main.py`

Runs the interactive terminal chat app.

It accepts user questions, calls the RAG pipeline, prints the answer, and shows
the retrieved source chunks with distances.

## Important Concepts Learned So Far

### Ingestion vs Querying

Ingestion prepares the knowledge base:

```text
python src\ingest.py
```

Querying uses the prepared knowledge base:

```text
python src\main.py
```

This separation is closer to how real RAG systems are built.

### Why Reset The Collection?

The current ingestion flow resets the ChromaDB collection before adding chunks.

This prevents duplicate or stale chunks while learning. In production, this
would usually be replaced with smarter document versioning or incremental
updates.

### What Distance Means

Search results include a `distance`.

Lower distance usually means the retrieved chunk is more semantically similar
to the user question.

## Current Status

Implemented:

- Load text documents
- Chunk documents
- Create embeddings
- Store chunks in ChromaDB
- Reset vector collection during ingestion
- Retrieve relevant chunks
- Generate local answers with Ollama
- Print retrieved sources in the terminal

Next improvements:

- Ask the model to cite source labels directly in the answer
- Improve chunking so it splits by paragraphs instead of raw characters
- Add a Streamlit UI
- Add evaluation questions and expected answers
- Add support for PDF and Markdown files
