import os
from langchain_groq import ChatGroq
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

def planner_node(state):
    """Planner Node:
    - It takes the user's original request and breaks it down into a plan of 3 logical
      steps that can be executed sequentially.
    """
    print("--- PLANNING STEPS ---")
    request = state["user_request"]
    
    prompt = f"""You are a Task Planner. 
    Break the following request into exactly 3 logical steps:
    Request: {request}
    
    Return only the steps as a numbered list. Do not explain them."""
    
    response = _get_llm().invoke(prompt)
    # Split the response into a list of strings
    steps = [s.strip() for s in response.content.split("\n") if s.strip()]
    
    return {"plan": steps, "current_step_index": 0}


