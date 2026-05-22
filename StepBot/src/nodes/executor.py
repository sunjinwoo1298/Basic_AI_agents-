from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

_llm = None

if _llm is not None:
    def _get_llm():
        return _llm
    
def _get_llm():
    global _llm
    if _llm is not None:
        return _llm
    groq_api_key = os.getenv("GROQ_API_KEY")
    groq_model = os.getenv("GROQ_MODEL_NAME")
    if not groq_api_key or not groq_model:
        raise RuntimeError(
            "Missing GROQ configuration. Set GROQ_API_KEY and GROQ_MODEL_NAME in your environment or .env"
        )
    _llm = ChatGroq(api_key=groq_api_key, model=groq_model)
    return _llm

def executor_node(state):
    """
    Executes a single step from the plan.
    """
    index = state["current_step_index"]
    current_step = state["plan"][index]
    
    print(f"--- EXECUTING {current_step} ---")
    
    prompt = f"""Execute this specific step for the user request.
    Full Request: {state['user_request']}
    Current Step to Perform: {current_step}
    Previous Progress: {state['results']}
    
    Provide a detailed and helpful response for this step."""
    
    response = _get_llm().invoke(prompt)
    
    # We append the new result to the results list
    new_results = state["results"] + [f"{current_step}: {response.content}"]
    
    return {
        "results": new_results, 
        "current_step_index": index + 1
    }