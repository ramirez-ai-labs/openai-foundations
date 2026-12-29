# OpenAI Foundations

Short, runnable OpenAI API demos for function calling and retrieval, with setup instructions in each project README.

## Demos

| Demo | What it shows | Start here |
|---|---|---|
| Function calling | Responses API tools with a FastAPI backend and React UI | [Run in 5 minutes](function-calling-demo/README.md#run-in-5-minutes) |
| PDF RAG example | PDF ingestion, retrieval, and Q&A components with a local storage limitation | [Project guide](rag-pdf-demo/README.md) |
| RAG vision scaffold | Image upload flow and a placeholder Q&A endpoint | [Project status](rag-vision-demo/README.md) |

For trace-based agent evaluation, see [agent-eval-lab](https://github.com/ramirez-ai-labs/agent-eval-lab).
See the [five-minute portfolio walkthrough](https://github.com/ramirez-ai-labs/agent-eval-lab/blob/codex/add-five-minute-portfolio-walkthrough/DEMO_WALKTHROUGH.md) for a short presentation of the function-calling demo and its evaluated trace example.

## Repository structure

- `notebooks/` — API tutorials and experiments
- `shared/` — notes on where demo-specific API and retrieval code lives
- Each demo directory — application code and its README
