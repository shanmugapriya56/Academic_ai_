# Academic RAG Chatbot

A locally running AI-powered academic chatbot that allows users to upload PDF documents and ask questions based on their content. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate contextual answers using a local Large Language Model.

## Features

- Upload academic PDF documents
- Extract text from PDFs
- Split documents into smaller chunks
- Generate embeddings using Nomic Embedding Model
- Store document chunks and embeddings in ChromaDB
- Retrieve relevant content using semantic similarity search
- Generate answers using Qwen 2.5 3B
- Local AI processing through Ollama
- PDF-based question answering

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **LLM Runtime:** Ollama
- **LLM Model:** Qwen 2.5 3B (`qwen2.5:3b`)
- **Embedding Model:** `nomic-embed-text`
- **Vector Database:** ChromaDB
- **PDF Processing:** pypdf

## Project Structure

```text
academic_rag/
├── backend/
│   ├── app.py
│   ├── check_pdf.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── ingest.py
│   ├── pdf_processor.py
│   ├── rag.py
│   ├── retriever.py
│   └── vector_store.py
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── documents/
│   └── Uploaded PDF files
├── chroma_db/
│   └── Vector database storage
├── .venv/
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- Ollama
- Qwen 2.5 3B model
- Nomic Embedding model

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd academic_rag
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama models

Install Ollama from:

https://ollama.com/

Pull the required models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

## Running the Project

Start Ollama and make sure the models are available.

From the project root, run:

```bash
python backend/app.py
```

Open the local web address displayed in your terminal in your browser.

## How It Works

1. Upload a PDF document through the chatbot.
2. The backend extracts text from the PDF.
3. The text is split into smaller chunks.
4. Nomic converts the chunks into embeddings.
5. ChromaDB stores the chunks, embeddings, and metadata.
6. When a question is asked, the system searches for relevant chunks.
7. Retrieved context is passed to Qwen.
8. Qwen generates an answer and returns it to the chatbot.

## RAG Pipeline

**PDF → Text Extraction → Chunking → Embeddings → ChromaDB → Retrieval → Qwen → Answer**

## Note

This project runs locally using Ollama. Answers depend on the quality of the uploaded PDF, extracted text, and retrieved context. The chatbot is designed to answer based on the uploaded document, but may not perfectly reject unrelated questions.

---

Developed as an academic AI project to explore document processing, embeddings, vector databases, and Retrieval-Augmented Generation (RAG).

## 🚀 Future Improvements

The project will be further improved with the following features:

- **Strict PDF-Based Answering:** Prevent the chatbot from answering unrelated questions and ensure responses are grounded in the uploaded PDF content.
- **Page Number Citations:** Include page numbers and source document names alongside answers to make information easier to verify.
- **Multi-PDF Support:** Allow users to upload multiple PDFs and retrieve relevant information across multiple documents.
- **Chat History:** Save previous conversations and allow users to revisit their chat sessions.
- **OCR Support:** Extract text from scanned PDFs and image-based documents using Optical Character Recognition (OCR).

These improvements aim to make the chatbot more reliable, accurate, user-friendly, and useful for academic learning.
