from langgraph.graph import END, START, StateGraph

if __package__:
    # Package mode: `python -m src.main`
    from .nodes.researcher import research_node
    from .nodes.critic import critic_node
    from .nodes.writer import writer_node
    from .state import AgentState
else:
    # Script mode: `python main.py` from within `src/`
    from nodes.researcher import research_node
    from nodes.critic import critic_node
    from nodes.writer import writer_node
    from state import AgentState


workflow = StateGraph(AgentState)

workflow.add_node("researcher", research_node)
workflow.add_node("critic", critic_node)
workflow.add_node("writer", writer_node)

workflow.add_edge(START, "researcher")
workflow.add_edge("researcher", "critic")

def should_continue(state):
    """
        This function checks the Critic's feedback.
        If it says 'PASS', we go to the writer.
        Otherwise, we go back to the researcher for more info.
    """
    feedback = (state.get("feedback") or "").strip().upper()
    current_round = int(state.get("current_round", 0))
    max_rounds = int(state.get("max_rounds", 3))

    if "PASS" in feedback or current_round >= max_rounds:
        return "writer"
    return "researcher"

workflow.add_conditional_edges(
    "critic",
    should_continue,
    {
        "writer": "writer",
        "researcher": "researcher"
    }
)

workflow.add_edge("writer", END)

app = workflow.compile()


