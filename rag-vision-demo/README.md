# RAG Vision Scaffold

The React UI uploads images to a FastAPI backend. The backend stores files locally, tracks uploads in memory, and returns a placeholder from the Q&A endpoint. The retrieval index, ingestion script, and live vision calls are planned.

## Run locally

From `rag-vision-demo/backend/`, install the backend requirements and the multipart upload dependency:

```bash
python -m pip install -r requirements.txt python-multipart
uvicorn main:app --reload
```

Set `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_API_BASE`, and `AZURE_OPENAI_API_VERSION` in the backend environment or a local `.env` before starting FastAPI. The scaffold constructs the Azure client at startup.

From `rag-vision-demo/frontend/` in a second terminal:

```bash
npm ci
npm start
```

Use `http://localhost:8000/docs` to try the upload and query endpoints from the backend's own origin. The React app runs at `http://localhost:3000` and needs a local proxy or backend CORS configuration to call those endpoints from the browser.

## Proposed architecture
```mermaid
flowchart TD
	 User[User/Developer] -->|Uploads Image| Frontend[React Frontend]
	 Frontend -->|POST /upload| Backend[FastAPI Backend]
	 Backend -->|Save Image| Data[Local Storage]
	 Backend -->|Trigger ingestion| VisionDB[VisionDB]
	 Frontend -->|Ask question| Backend
	 Backend -->|Query VisionDB| VisionDB
	 Backend -->|Call OpenAI| OpenAI[AzureOpenAI]
	 OpenAI -->|LLM Answer| Backend
	 Backend -->|Return answer| Frontend
	 Frontend -->|Display answer| User
```
