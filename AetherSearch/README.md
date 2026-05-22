# AetherSearch

Scaffold for the AetherSearch agent.

Structure:
- `src/` — source code
- `src/main.py` — entry point
- `src/graph.py` — graph structures
- `src/state.py` — state dataclass
- `src/nodes/` — worker node logic
- `src/tools/` — external API wrappers

Setup:
1. Create a virtual environment: `python -m venv .venv`
2. Activate it and install dependencies: `pip install -r requirements.txt`
3. Set API keys in `.env`

Run:
`python -m src.main`
