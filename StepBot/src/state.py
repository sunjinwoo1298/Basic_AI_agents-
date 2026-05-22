from typing import TypedDict, List

class TaskState(TypedDict):
    user_request: str        # The original complex prompt
    plan: List[str]          # The list of steps (Step 1, Step 2, etc.)
    results: List[str]       # The output generated for each step
    current_step_index: int  # Tracking progress