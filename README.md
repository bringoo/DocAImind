# DocAImind

## AI-Powered Document Intelligence & RAG System

DocAImind is an AI-powered document intelligence application that allows users to upload PDF documents and ask questions about their content using natural language.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents before generating an answer with an LLM.

---

## 🚀 Features

- 📄 Upload PDF documents
- 📚 Support multiple PDF documents
- 🔍 Extract text from PDFs
- ✂️ Intelligent document chunking
- 🧠 Generate semantic embeddings
- 🗄️ Store embeddings using FAISS
- 🔎 Semantic similarity search
- 🤖 LLM-powered question answering
- 📑 Source and page-aware retrieval
- ⚡ FastAPI backend
- 🎨 Streamlit frontend

---

## 🏗️ Architecture

```text
                    User
                      │
                      ▼
             ┌─────────────────┐
             │    Streamlit    │
             │    Frontend     │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │     FastAPI     │
             │     Backend     │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │  PDF Extraction │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │     Chunking    │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │    Embeddings   │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │  FAISS Vector   │
             │    Database     │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │    Retrieval    │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │       LLM       │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │ Answer + Sources│
             └─────────────────┘
🔄 RAG Workflow
1. Upload

The user uploads one or more PDF documents through the Streamlit interface.

2. PDF Extraction

The FastAPI backend extracts text from the PDF while preserving page information.

3. Chunking

The extracted text is divided into smaller overlapping chunks.

Each chunk contains metadata including:

Source filename
Page number
Chunk number
4. Embeddings

Each chunk is converted into a semantic vector representation using an embedding model.

5. Vector Database

The embeddings are stored in a FAISS vector database.

New documents can be added to the existing vector database.

6. Retrieval

When the user asks a question, the system performs semantic similarity search and retrieves the most relevant document chunks.

7. Generation

The retrieved context is provided to the LLM, which generates an answer based on the available document information.

8. Sources

The application provides source information such as the document name and page number for retrieved content.

📂 Project Structure
DocAImind/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── ...
│
├── frontend/
│   ├── app.py
│   └── ...
│
├── .gitignore
├── README.md
└── .env.example
🛠️ Technologies
Python
FastAPI
Streamlit
LangChain
FAISS
OpenAI Embeddings
Large Language Models
PyPDF
Uvicorn
⚙️ Installation
1. Clone the repository
git clone https://github.com/bringoo/DocAImind.git
cd DocAImind
2. Create a virtual environment

For Windows:

python -m venv venv

Activate it:

venv\Scripts\activate
3. Install dependencies
pip install -r backend/requirements.txt
🔑 Environment Variables

Create a .env file and add your API key:

OPENAI_API_KEY=your_api_key_here

Never commit your .env file or expose your API key publicly.

▶️ Running the Application
Start the Backend

Open a terminal:

cd backend
venv\Scripts\activate
uvicorn app.main:app --reload

The backend runs at:

http://127.0.0.1:8000
Start the Frontend

Open another terminal:

cd frontend
streamlit run app.py

The Streamlit application runs at:

http://localhost:8501
💬 Example Questions

After uploading documents, users can ask questions such as:

What is the applicant's name?

What is the applicant's educational background?

What teaching experience does the applicant have?

What technical skills are mentioned?

What is the main topic of the research paper?

The system retrieves relevant document content before generating the answer.

🔐 Security

The following files and directories should never be committed to GitHub:

.env
venv/
vector_db/
uploaded_files/
*.faiss
*.pkl

Uploaded documents and API credentials should remain local.

🚧 Current Limitations
Vector database is currently stored locally.
Uploaded documents are stored locally.
No authentication system yet.
No document deletion interface yet.
No conversation memory yet.
Retrieval currently uses similarity search.
🔮 Future Improvements
Document management
Delete individual documents
Conversation history
Retrieval reranking
Hybrid search
Authentication
Cloud vector database
Docker deployment
Production deployment
Retrieval evaluation and monitoring
👩‍💻 Author

Nageen Naeem

AI / ML Engineer

DocAImind was developed as a practical implementation of Retrieval-Augmented Generation and AI-powered document intelligence.