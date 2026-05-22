import os
import json
from dotenv import load_dotenv

if __package__:
    # Recommended: run from `AetherSearch/` as `python -m src.main`
    from .graph import app
else:
    # Allow running from within `src/` as `python main.py`
    from graph import app

load_dotenv()

def run_agent(user_task: str):
    """
    Main function to run the agent with a given user task.
    """
    initial_state = {
        "task": user_task,
        "results": [],
        "report": "",
        "feedback": "",
        "current_round": 0,
        "max_rounds": 3,
        "report_path": ""
    }

    for output in app.stream(initial_state):
        for node_name, node_output in output.items():
            print(f"Node: {node_name}, Output: {json.dumps(node_output, indent=2)}")

    final_state = app.invoke(initial_state)

    print("\n" + "="*50)
    print("SERPENTINE RESEARCH REPORT")
    print("="*50 + "\n")
    print(final_state["report"])
    if final_state.get("report_path"):
        print("\nSaved markdown report:")
        print(final_state["report_path"])
    print("\n" + "="*50)

if __name__ == "__main__":
    user_task = input("Enter your research task: ")
    run_agent(user_task)