import os
from dotenv import load_dotenv

if __package__:
    from ..tools.report_tool import save_markdown_report
else:
    from tools.report_tool import save_markdown_report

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

def writer_node(state):
    """Write Node:
    -  It taeks the "results" from the state and synthesizes them into a final structured Markdown report.
    """

    task = state["task"]
    all_results = "\n".join(state["results"])  # concatenate all results into a single string

    prompt = f"""You are a Technical Writer. 
    User Task: {task}
    Research Data: {all_results}
    
    Using the research data provided, write a comprehensive and professional report.
    Use Markdown formatting with clear headings, bullet points, and a summary.
    If the research contains conflicting data, highlight it.
    
    Do not mention the 'Critic' or the 'Researcher' agents. Write this for the end user.
    """

    llm = _get_llm()
    response = llm.invoke(prompt)
    report_markdown = response.content
    report_path = save_markdown_report(task=task, markdown_text=report_markdown)

    return {"report": report_markdown, "report_path": report_path}