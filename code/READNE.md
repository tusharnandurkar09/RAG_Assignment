# Sanskrit Document Retrieval-Augmented Generation (RAG) System

## Project Overview

This project implements a CPU-based Retrieval-Augmented Generation (RAG) system for Sanskrit documents. The system loads Sanskrit text from a `.docx` file, processes and indexes the content using semantic embeddings, retrieves relevant context using FAISS vector search, and generates responses using the TinyLlama language model through Ollama.

---

## Features

- Sanskrit document ingestion
- Text chunking and preprocessing
- Semantic search using FAISS
- CPU-only inference
- Query-answering system
- Retrieval-Augmented Generation (RAG) pipeline

---

## Technologies Used

- Python
- Sentence Transformers
- FAISS
- Ollama
- TinyLlama
- NumPy
- python-docx

---

## Project Structure

```text
RAG_Sanskrit_Tushar/
│
├── code/
│   ├── rag_pipeline.py
│   └── requirements.txt
│
├── data/
│   └── Rag-docs.docx
│
├── report/
│   └── report.docx
│
└── README.md
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/tusharnandurkar09/RAG_Assignment.git
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Install Ollama

Download and install Ollama:

https://ollama.com/download

---

### 4. Download TinyLlama Model

```bash
ollama run tinyllama
```

---

## Running the Project

Navigate to the `code` folder:

```bash
cd code
```

Run the RAG pipeline:

```bash
python rag_pipeline.py
```

---

## Sample Query

```text
What is the main topic?
```

---

## System Workflow

1. Load Sanskrit document
2. Extract text from `.docx`
3. Split text into chunks
4. Generate embeddings
5. Store embeddings in FAISS vector database
6. Accept user query
7. Retrieve relevant chunks
8. Generate response using TinyLlama

---

## Model Details

| Component | Model |
|---|---|
| Embedding Model | paraphrase-multilingual-MiniLM-L12-v2 |
| LLM | TinyLlama |
| Vector Database | FAISS |

---

## CPU Optimization

- Lightweight multilingual embedding model used
- TinyLlama used for CPU inference
- FAISS used for fast vector retrieval
- No GPU dependency

---

## Future Improvements

- Add Streamlit web interface
- Improve Sanskrit preprocessing
- Add PDF support
- Add transliteration support
- Improve retrieval accuracy

---

## Author

Tushar Nandurkar

---

## Conclusion

This project successfully demonstrates a working Sanskrit Retrieval-Augmented Generation (RAG) system using CPU-only inference. The system efficiently retrieves relevant Sanskrit text and generates contextual answers using modern NLP techniques.