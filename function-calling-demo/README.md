# Function calling with the Responses API

![Illustrative preview of the function-calling demo](assets/demo-preview.svg)

A small FastAPI + React example of the complete tool cycle: the model requests a function, the backend executes a local sample function, and its result goes back to the model for a final answer. The weather, calendar, and translation tools return sample data; they do not call external services.

For a five-minute walkthrough of this demo and a trace-based agent evaluation, see the [portfolio walkthrough](https://github.com/ramirez-ai-labs/agent-eval-lab/blob/codex/add-five-minute-portfolio-walkthrough/DEMO_WALKTHROUGH.md).

## Run in 5 minutes

Requirements: Python 3.10+, Node.js 18+, and an OpenAI API key.

1. From this directory, create `backend/.env`:

   ```env
   OPENAI_API_KEY=your-key
   OPENAI_MODEL=gpt-6-luna
   ```

2. Install backend dependencies and start the API:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r backend/requirements.txt
   uvicorn backend.main:app --reload
   ```

3. In another terminal, start the UI:

   ```bash
   cd frontend
   npm install
   npm start
   ```

4. Ask “What is the weather in Paris?” at `http://localhost:3000`. The response shows the tool call and the final answer. The API docs are at `http://localhost:8000/docs`.

Set `OPENAI_MODEL` to another model available to your API project if needed. The model default is the current cost-efficient GPT-6 Luna model.

## Run the backend tests

From `function-calling-demo/` after installing backend dependencies:

```bash
python -m pytest backend/tests
```

The test suite uses a mocked Responses API and runs without credentials.

## How it works

`backend/main.py` defines strict function schemas. `backend/openai_client.py` calls `client.responses.create`, executes returned function calls through the local registry, sends `function_call_output` items back using `previous_response_id`, and stops after five tool turns. The browser only talks to FastAPI; the API key stays on the backend.
