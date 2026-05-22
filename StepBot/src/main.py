import os
from dotenv import load_dotenv
from .graph import app

# 1. Load your GROQ_API_KEY from the .env file
load_dotenv()

def run_task_bot(query: str):
    """
    Initializes the TaskState and executes the LangGraph workflow.
    """
    print(f"\nNew Request Received: '{query}'")
    print("-" * 50)

    # 2. Define the Initial State
    # This matches the TypedDict in our state.py
    initial_state = {
        "user_request": query,
        "plan": [],
        "results": [],
        "current_step_index": 0
    }

    # 3. Stream the execution
    # .stream() allows us to see the "Log" of which node is currently working
    # This is excellent for debugging and showing progress in a UI
    final_state = None
    for output in app.stream(initial_state):
        for node_name, state_update in output.items():
            print(f"📍 Node Completed: [{node_name.upper()}]")
            
            # If we just finished a step in the executor, show the index
            if node_name == "executor":
                step_num = state_update.get("current_step_index", 0)
                print(f"   ✅ Finished Step {step_num}")
            
            # Store the latest state to print at the very end
            final_state = state_update

    # 4. Final Output Formatting
    # After the graph hits END, we display the structured results
    print("\n" + "="*50)
    print("📋 FINAL STRUCTURED OUTPUT")
    print("="*50)
    
    # Re-invoke one last time to get the absolute final state object
    # (or use the last yielded output from the stream)
    result = app.invoke(initial_state)
    
    for i, step_result in enumerate(result["results"], 1):
        print(f"\n[PHASE {i}]")
        print(step_result)

    print("\n" + "="*50)
    print("✅ Task Execution Complete.")

if __name__ == "__main__":
    # Example Request: A complex task that needs clear steps
    user_input = input("Enter a complex task for StepBot to execute: ")
    
    # Ensure the API key is present before running
    if not os.getenv("GROQ_API_KEY"):
        print("❌ Error: GROQ_API_KEY not found in .env file.")
    else:
        run_task_bot(user_input)