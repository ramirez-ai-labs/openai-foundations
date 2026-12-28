# RAG PDF Demo

> The ingestion script and API currently use separate in-memory Chroma clients. Running ingestion in a separate process does not populate the API's collection. End-to-end Q&A over uploaded PDFs requires a shared persistent collection and matching embedding configuration.

## Ingestion Process

The separate ingestion script demonstrates chunking PDFs and embedding them with Azure OpenAI.

### What Ingestion Does
- Splits PDFs into text chunks
- Generates embeddings for each chunk using OpenAI
- Stores chunks and embeddings in ChromaDB for retrieval

### How to Run Ingestion
1. Place your PDF(s) in the `backend/data/` folder (upload via UI or manually).
2. Activate your Python environment:
	```sh
	source openai-env/bin/activate
	```
3. From `rag-pdf-demo/backend/`, run the ingestion script with an Azure embedding deployment configured via `AZURE_OPENAI_DEPLOYMENT`:
	```sh
	python ingest.py
	```
4. The script processes PDFs in `backend/data/` and stores results in Chroma for the lifetime of the ingestion process.

## Intended architecture
```mermaid
flowchart TD
	 User[User/Developer] -->|Uploads PDF| Frontend[React Frontend]
	 Frontend -->|POST /upload| Backend[FastAPI Backend]
	 Backend -->|Save PDF| Data[Local Storage]
	 Backend -->|Run ingestion separately| ChromaDB[ChromaDB]
	 Frontend -->|Ask question| Backend
	 Backend -->|Query ChromaDB| ChromaDB
	 Backend -->|Call OpenAI| OpenAI[AzureOpenAI]
	 OpenAI -->|LLM Answer| Backend
	 Backend -->|Return answer| Frontend
	 Frontend -->|Display answer| User
```

## Overview
This project demonstrates Retrieval-Augmented Generation (RAG) on PDFs using OpenAI, FastAPI, ChromaDB, and React. It is designed to showcase advanced developer experience, best practices, and full-stack AI integration.

## Why This Project?
- **Full-stack AI Integration:** Combines FastAPI backend, React frontend, and OpenAI APIs for a seamless developer workflow.
- **Developer Experience:** Features robust error handling, clear UI feedback, modular code, and onboarding documentation.
- **Best Practices:** Demonstrates CORS handling, decoupled ingestion, and scalable architecture.
- **Extensibility:** Easily add new document types, models, or retrieval strategies.
- **Production Readiness:** Follows patterns for reliability, security, and maintainability.

## Skills Demonstrated
- FastAPI backend engineering
- React frontend development
- OpenAI API integration (AzureOpenAI)
- Retrieval-Augmented Generation (RAG) pipeline
- Error handling and user feedback
- Technical documentation and onboarding
- Developer enablement and best practices

## Getting Started

### Backend Setup (FastAPI)

Run these commands from `rag-pdf-demo/backend/`. The API uses `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_API_BASE`, `AZURE_OPENAI_API_VERSION`, and an Azure chat deployment in `AZURE_OPENAI_DEPLOYMENT` when handling queries.

1. Activate your Python environment:
	```sh
	source openai-env/bin/activate
	```
2. Install dependencies:
	```sh
	pip install -r requirements.txt
	```
3. Start the backend:
	```sh
	uvicorn main:app --reload
	```

### Frontend Setup (React)
1. Install dependencies:
	```sh
	cd rag-pdf-demo/frontend
	npm install
	```
2. Start the frontend:
	```sh
	npm start
	```

### Usage
- Upload a PDF using the web UI.
- The query endpoint demonstrates retrieval and answer generation. It needs the shared collection described above to answer from ingested PDFs.

## Developer Experience Highlights
- **Error Handling:** Clear feedback for upload and query errors in the UI.
- **CORS:** Seamless frontend-backend integration.
- **Modular Code:** Easy to extend and maintain.
- **Documentation:** Step-by-step onboarding for new developers.

## Onboarding Steps
1. Clone the repository and set up Python/Node environments.
2. Configure your OpenAI/Azure credentials in `.env`.
3. Run backend and frontend as described above.
4. Explore the codebase: backend (`main.py`), frontend (`src/App.js`).
5. Review the Mermaid diagram for architecture understanding.
6. Extend the pipeline or UI as needed for your use case.

## Contact & Community
For questions, feedback, or collaboration, open an issue or reach out via GitHub.

---
Use the upload and ingestion components independently while the shared retrieval store is being connected.