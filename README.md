# Researcher Agent Workspace

This repository is a small workspace for experimenting with three related agent projects. Each project is self-contained and has its own dependencies, entry point, and runtime style.

## Projects

### AetherSearch
An iterative research agent built with LangGraph. It gathers context from web sources, reviews the result with a critic loop, and writes a markdown report to the `Report/` folder.

Key files:
- `AetherSearch/src/main.py` - console entry point
- `AetherSearch/src/graph.py` - research / critic / writer workflow
- `AetherSearch/src/tools/report_tool.py` - saves generated reports

### StepBot
A Streamlit-based planner and executor workflow. It breaks a task into steps, runs each step sequentially, and displays the results in a simple web UI.

Key files:
- `StepBot/streamlit_app.py` - Streamlit app entry point
- `StepBot/src/main.py` - command-line runner
- `StepBot/src/graph.py` - planner / executor workflow

### OmniContext
A multimodal context and retrieval scaffold. It includes storage, ingest, and agent directories, plus a SQLite vector database wrapper for document search.

Key files:
- `OmniContext/src/storage/sqlite_db.py` - SQLite vector store wrapper
- `OmniContext/src/ingest/` - document and image ingestion helpers
- `OmniContext/src/agents/` - RAG and vision agent placeholders

## Setup

Each project has its own `requirements.txt`, so install dependencies per folder:

```bash
cd AetherSearch
pip install -r requirements.txt

cd ../StepBot
pip install -r requirements.txt

cd ../OmniContext
pip install -r requirements.txt
```

## Run

- AetherSearch: `python -m src.main` from inside `AetherSearch/`
- StepBot CLI: `python -m src.main` from inside `StepBot/`
- StepBot UI: `streamlit run streamlit_app.py` from inside `StepBot/`

## Notes

- AetherSearch and StepBot rely on `GROQ_API_KEY` and `GROQ_MODEL_NAME` in environment variables or a `.env` file.
- AetherSearch also writes generated reports into `AetherSearch/Report/`.
- OmniContext currently looks like an in-progress foundation, so some modules may be placeholders.