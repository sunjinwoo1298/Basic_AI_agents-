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


def _search_duckduckgo(query: str, k: int = 5) -> str:
    """DuckDuckGo search via langchain_community (no API key required)."""
    try:
        from langchain_community.utilities import DuckDuckGoSearchAPIWrapper

        ddg = DuckDuckGoSearchAPIWrapper(max_results=k)
        return ddg.run(query)
    except Exception as exc:
        return f"DuckDuckGo lookup failed: {exc}"


def _search_wikipedia(query: str) -> str:
    """Wikipedia lookup via langchain_community (no API key required)."""
    try:
        from langchain_community.utilities import WikipediaAPIWrapper

        wiki = WikipediaAPIWrapper(top_k_results=3, doc_content_chars_max=2000)
        return wiki.run(query)
    except Exception as exc:
        return f"Wikipedia lookup failed: {exc}"


def research_node(state):
    """Researcher node: gather evidence from DDG + Wikipedia and summarize."""
    query = state["task"]

    ddg_text = _search_duckduckgo(query, k=5)
    wiki_text = _search_wikipedia(query)

    context = (
        f"DuckDuckGo Results:\n{ddg_text}\n\n"
        f"Wikipedia Results:\n{wiki_text}"
    )

    prompt = f"""You are a world-class researcher.
Task: {query}

Sources:
{context}

Provide a concise, factual summary of the most important points.
Do not add your own opinion."""

    llm = _get_llm()
    response = llm.invoke(prompt)
    return {"results": [response.content]}
