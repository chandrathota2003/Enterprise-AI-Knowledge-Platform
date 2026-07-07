# Enterprise AI Knowledge Platform

A full-stack enterprise RAG application for chatting with uploaded PDF documents. The platform uses a FastAPI backend, ChromaDB vector storage, local sentence-transformer embeddings, Groq/OpenAI-compatible LLM calls, and a Next.js chat-first frontend with document upload and removal built into the assistant page.

## Features

- PDF upload and indexing from the frontend
- Document removal from the knowledge base
- Chat-style assistant UI with chat history
- Retrieval-augmented answers grounded in uploaded documents
- Source citations with document, page, and section metadata
- Conversation memory through backend chat sessions
- Query rewriting for follow-up questions
- LLM router for RAG, comparison, insights, analytics, and cross-document questions
- Hybrid retrieval with semantic search, BM25, reciprocal-rank fusion, reranking, and context compression
- SQLite metadata storage and ChromaDB vector storage

## Tech Stack

Backend:
- FastAPI
- SQLAlchemy + SQLite
- ChromaDB
- Sentence Transformers
- LangGraph
- Groq via OpenAI-compatible API

Frontend:
- Next.js
- React
- TypeScript
- Tailwind CSS
- Axios
- Lucide icons

## Project Structure

```text
enterprise_RAG/
  backend/
    agents/          # LangGraph agent nodes and routing graph
    database/        # SQLite setup and SQLAlchemy models
    routers/         # FastAPI routes
    schemas/         # Pydantic request/response models
    services/        # RAG, ingestion, retrieval, LLM, analytics services
    utils/           # Chroma and embedding utilities
    main.py          # FastAPI app entrypoint
  frontend/
    app/             # Next.js app routes
    components/      # Chat UI, sidebar, document panel
    services/        # API client
    types/           # Shared frontend types
  tests/             # Smoke scripts for retrieval and ingestion
  requirements.txt
```

## Environment Variables

Create a root `.env` file:

```env
APP_NAME=Enterprise AI Knowledge Platform
APP_ENV=development

CHROMA_PERSIST_DIR=./data/chroma
UPLOAD_DIR=./data/uploads

EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

CHUNK_SIZE=512
CHUNK_OVERLAP=64
TOP_K_RESULTS=3

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.1-8b-instant
```

For frontend deployment, set:

```env
NEXT_PUBLIC_API_BASE_URL=https://your-backend-url/api
```

Local frontend fallback is:

```text
http://127.0.0.1:8000/api
```

## Local Setup

### 1. Backend

```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

Start the backend:

```bash
uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Health check:

```text
http://127.0.0.1:8000/health
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:3000/assistant
```

## Main API Routes

```text
GET    /health
POST   /api/upload
GET    /api/documents
GET    /api/documents/{document_id}
DELETE /api/documents/{document_id}
POST   /api/query
POST   /api/assistant
GET    /api/assistant/sessions
GET    /api/assistant/sessions/{session_id}
GET    /api/analytics
POST   /api/compare
POST   /api/documents/{document_name}/insights
```

## Frontend Experience

The deployed UI is intentionally assistant-first:

- `/` redirects to `/assistant`
- Chat history appears in the left sidebar
- Document upload/removal appears in the right panel
- The assistant remains the central workspace
- Other old feature routes redirect back to `/assistant`

Users can upload PDFs, ask questions, compare documents, generate insights, and remove documents from the same page.

## Verification

Backend compile:

```bash
.\venv\Scripts\python.exe -m compileall backend
```

Frontend lint:

```bash
cd frontend
npm run lint
```

Frontend production build:

```bash
cd frontend
npm run build
```

## Deployment Notes

Deploy backend and frontend separately.

Backend:
- Install `requirements.txt`
- Set the root `.env` values as platform environment variables
- Start with:

```bash
uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

Render backend settings:

```text
Build Command: pip install -r requirements.txt
Start Command: uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

The embedding model is loaded lazily on the first upload/query so the web service can bind to Render's assigned port quickly.

Frontend:
- Deploy the `frontend/` directory
- Set:

```env
NEXT_PUBLIC_API_BASE_URL=https://your-backend-url/api
```

Important:
- Do not commit `.env`
- Do not commit `enterprise_rag.db`
- Do not commit `data/chroma`
- Do not commit `data/uploads`
- Uploaded documents and vector data should be handled with persistent storage in production

## Notes

The first backend startup may take longer because the sentence-transformer embedding model may need to download or initialize. After documents are uploaded, chunks are persisted in ChromaDB and metadata is stored in SQLite.
