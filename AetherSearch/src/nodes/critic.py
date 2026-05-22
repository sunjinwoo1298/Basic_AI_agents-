import os
from dotenv import load_dotenv

load_dotenv()

_llm = None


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
    from langchain_groq import ChatGroq

    _llm = ChatGroq(api_key=groq_api_key, model=groq_model)
    return _llm

def critic_node(state):
    """Critic Node:
    - It takes the "results" from the state and evaluates their quality
    """

    task = state["task"]
    result = state["results"][-1]  # Get the most recent result

    prompt = f""" You are a world-class critic.
    Original Task: {task}
    Current Result: {result}
    Your goal: Evaluate if the research is comprehensive and answers all parts of the task.
    
    If it is sufficient, reply with exactly one word: "PASS".
    If it is insufficient, provide specific feedback on what is missing
    """

    llm = _get_llm()
    response = llm.invoke(prompt)
    feedback = response.content.strip()  # removes whitespace from both ends of a string.

    current_round = int(state.get("current_round", 0)) + 1

    return {"feedback": feedback, "current_round": current_round}