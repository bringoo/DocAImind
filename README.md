# 📚 DocAImind — Intelligent Document Q&A System

> An end-to-end Retrieval-Augmented Generation (RAG) application for asking grounded questions about PDF documents using semantic search, FAISS, and OpenAI.

## 🚀 Live Application

**Live Demo:**  
https://docaimind.streamlit.app/

**Backend API:**  
https://docaimind.onrender.com

**GitHub Repository:**  
https://github.com/bringoo/DocAImind

---

## 📌 Overview

DocAImind is an Intelligent Document Question-Answering system built using Retrieval-Augmented Generation (RAG).

The application allows users to upload PDF documents and ask natural-language questions about their content.

Instead of allowing the LLM to answer from its general knowledge, DocAImind retrieves relevant document chunks from a FAISS vector database and provides those chunks as context to the LLM.

The system is designed to reduce hallucinations by restricting generated answers to information available in the uploaded documents.

---

## ✨ Key Features

- 📄 PDF document upload
- 📑 Multi-page PDF processing
- ✂️ Recursive text chunking
- 🧠 Dense semantic embeddings
- 🔎 FAISS vector similarity search
- 🎯 Retrieval relevance filtering
- 🤖 OpenAI LLM-powered answers
- 🛡️ Grounded responses to reduce hallucinations
- 📚 Page and chunk-level citations
- 🔍 Retrieved context inspection
- 📂 Collapsible retrieved-context sections
- 🌐 Publicly deployed application
- ⚡ FastAPI backend
- 🎨 Streamlit frontend

---

# 🏗️ System Architecture

```text
                    ┌─────────────────────┐
                    │      User           │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Streamlit Frontend  │
                    │   PDF Upload / Q&A   │
                    └──────────┬──────────┘
                               │
                               │ HTTP
                               ▼
                    ┌─────────────────────┐
                    │   FastAPI Backend   │
                    └──────────┬──────────┘
                               │
                 ┌─────────────┴─────────────┐
                 │                           │
                 ▼                           ▼
        ┌─────────────────┐        ┌─────────────────┐
        │ PDF Processing  │        │ User Question   │
        └────────┬────────┘        └────────┬────────┘
                 │                          │
                 ▼                          ▼
        ┌─────────────────┐        ┌─────────────────┐
        │ Text Chunking   │        │ FAISS Retrieval │
        └────────┬────────┘        └────────┬────────┘
                 │                          │
                 ▼                          ▼
        ┌─────────────────┐        ┌─────────────────┐
        │    Embeddings   │        │ Relevant Chunks │
        └────────┬────────┘        └────────┬────────┘
                 │                          │
                 ▼                          │
        ┌─────────────────┐                 │
        │ FAISS Vector DB │◄────────────────┘
        └─────────────────┘
                                           │
                                           ▼
                                ┌─────────────────────┐
                                │   Grounded Prompt   │
                                └──────────┬──────────┘
                                           │
                                           ▼
                                ┌─────────────────────┐
                                │     OpenAI LLM      │
                                └──────────┬──────────┘
                                           │
                                           ▼
                                ┌─────────────────────┐
                                │ Answer + Citations  │
                                └─────────────────────┘

🔄 RAG Pipeline
1. PDF Ingestion

The user uploads a PDF through the Streamlit interface.

The FastAPI backend receives the file and extracts its text page by page.

Each page retains its page number so that citations can later be generated.

2. Text Chunking

Extracted text is divided into smaller overlapping chunks using LangChain's RecursiveCharacterTextSplitter.

Current configuration:

chunk_size = 800
chunk_overlap = 100

The overlap helps preserve context when important information occurs across chunk boundaries.

Each chunk stores metadata:

source
page
chunk

Example:

Source: Cover Letter.pdf
Page: 1
Chunk: 3
3. Embeddings

Each chunk is converted into a dense vector representation using the configured embedding model.

These embeddings capture the semantic meaning of the document content.

4. Vector Database

DocAImind uses FAISS as the vector database.

The generated embeddings are indexed so that user questions can be compared against document chunks using semantic similarity.

5. Retrieval

When the user asks a question:

Who is the applicant?

the question is converted into an embedding and compared against the stored document embeddings.

The system retrieves the most relevant chunks.

A relevance threshold is applied to prevent unrelated chunks from being passed to the LLM.

6. Grounded Generation

The retrieved chunks are inserted into a controlled prompt.

The LLM is instructed to answer only from the supplied document context.

If the required information cannot be found, the system returns:

Information not found in the provided document.

This reduces the possibility of unsupported LLM answers.

7. Citations

Every generated response is associated with the retrieved document metadata.

Example:

[Page 1, Chunk 3]

The frontend also displays the source document and provides an expandable view of the retrieved context.

🛡️ Hallucination Prevention

A key design goal of DocAImind is grounded generation.

The system uses several safeguards:

Semantic retrieval
Retrieval relevance filtering
Strict system prompting
Document-only context
Explicit fallback for unavailable information
Page/chunk citations

🧩 Project Structure
DocAImind/
│
├── backend/
│   │
│   ├── app/
│   │   ├── api/
│   │   │   ├── health.py
│   │   │   ├── query.py
│   │   │   └── upload.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── prompts.py
│   │   │
│   │   ├── services/
│   │   │   ├── chunking_service.py
│   │   │   ├── embedding_Service.py
│   │   │   ├── pdf_Services.py
│   │   │   ├── rag_service.py
│   │   │   ├── retrieval_service.py
│   │   │   └── vector_Store.py
│   │   │
│   │   └── main.py
│   │
│   ├── requirements.txt
│   ├── retrevial_test.py
│   └── test_embedding.py
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
├── .gitignore
├── render.yaml
└── README.md

👤 Author

Nageen Naeem

AI / ML Engineer | Generative AI | RAG | LLM Applications

GitHub:

https://github.com/bringoo