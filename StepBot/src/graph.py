from langgraph.graph import StateGraph, END
from .state import TaskState
from .nodes.planner import planner_node
from .nodes.executor import executor_node


workflow = StateGraph(TaskState)


workflow.add_node("planner", planner_node)
workflow.add_node("executor", executor_node)


workflow.set_entry_point("planner")


workflow.add_edge("planner", "executor")


def should_continue(state: TaskState):
    """
    Checks if we have executed all steps in the plan.
    """
    plan = state["plan"]
    current_index = state["current_step_index"]
    

    if current_index < len(plan):
        return "continue"
    

    return "end"



workflow.add_conditional_edges(
    "executor",
    should_continue,
    {
        "continue": "executor", # Loop back to itself for the next step
        "end": END              # Exit the graph
    }
)

app = workflow.compile()