import os
from dotenv import load_dotenv
import streamlit as st

# Import the compiled workflow app from the package
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.set_page_config(page_title="StepBot", page_icon="🤖", layout="wide")


def lazy_load_app():
    """Lazily import the compiled workflow "app" to avoid importing heavy packages
    at module import time (helps avoid file-watcher issues)."""
    try:
        # local import to prevent Streamlit's watcher scanning heavy modules at startup
        from src.graph import app
        return app
    except Exception as e:
        raise RuntimeError(f"Failed to import workflow app: {e}")


def run_stepbot_workflow(task: str, mock: bool = False):
    """Run the workflow. If mock=True, return a fake plan/results for local testing.
    Returns final_state dict or raises on failure."""
    if mock:
        plan = [
            "Research background and gather sources",
            "Summarize findings and propose approach",
            "Write final deliverable and recommendations",
        ]
        results = [f"{p} — (mocked result)" for p in plan]
        return {"plan": plan, "results": results, "current_step_index": len(plan)}

    app = lazy_load_app()

    initial_state = {
        "user_request": task,
        "plan": [],
        "results": [],
        "current_step_index": 0,
    }

    # Stream and collect logs
    logs = []
    try:
        for output in app.stream(initial_state):
            for node_name, state_update in output.items():
                logs.append(f"Node finished: {node_name}")
        # final state
        final_state = app.invoke(initial_state)
        final_state.setdefault("logs", logs)
        return final_state
    except Exception:
        # Re-raise to be handled by caller UI
        raise


def render_ui():
    st.title("StepBot — Planner & Executor")
    st.markdown(
        "StepBot breaks a complex task into 3 clear steps, executes each, and displays structured results."
    )

    # Sidebar controls
    with st.sidebar:
        st.header("Settings")
        mock_mode = st.checkbox("Mock mode (no API calls)", value=False)
        show_logs = st.checkbox("Show logs", value=True)
        st.markdown("---")
        st.markdown("Ensure `GROQ_API_KEY` and `GROQ_MODEL_NAME` are set in `.env` when not using mock mode.")

    # Main input and layout
    col1, col2 = st.columns([2, 1])

    with col1:
        task = st.text_area("Describe your task", height=180, placeholder="E.g. Research and summarize recent papers on X and produce a short report.")
        submit = st.button("Run StepBot", use_container_width=True)

    with col2:
        st.metric("Mock Mode", "ON" if mock_mode else "OFF")
        st.markdown("### Quick Tips")
        st.write("- Enter a clear, specific task")
        st.write("- Use mock mode to test UI without API keys")

    if submit:
        if not task or not task.strip():
            st.warning("Please enter a task to run.")
            return

        if not mock_mode and not os.getenv("GROQ_API_KEY"):
            st.error("GROQ_API_KEY not found in environment. Add it to the .env file or enable mock mode.")
            return

        # Result containers
        plan_box = st.container()
        results_box = st.container()
        logs_box = st.expander("Logs") if show_logs else None

        with st.spinner("Running StepBot — planning and executing steps..."):
            try:
                final_state = run_stepbot_workflow(task, mock=mock_mode)

                plan = final_state.get("plan", [])
                results = final_state.get("results", [])

                # Present plan nicely
                with plan_box:
                    st.subheader("Planned Steps")
                    if plan:
                        for i, step in enumerate(plan, 1):
                            st.info(f"{i}. {step}")
                    else:
                        st.write("No plan returned.")

                # Present results with expanders and copy buttons
                with results_box:
                    st.subheader("Results per Step")
                    if results:
                        for i, res in enumerate(results, 1):
                            label = f"Phase {i}: {plan[i-1] if i-1 < len(plan) else 'Step'}"
                            with st.expander(label, expanded=(i == 1)):
                                st.write(res)
                                st.download_button(f"Download Phase {i}", res, file_name=f"phase_{i}.txt")
                    else:
                        st.write("No results returned.")

                # Logs
                if logs_box is not None:
                    with logs_box:
                        logs = final_state.get("logs", [])
                        for line in logs:
                            st.write(line)

                st.success("StepBot run complete.")

            except Exception as e:
                # If the error is from Streamlit watcher (e.g., torch proxy), present actionable guidance
                err_msg = str(e)
                st.error(f"Error running workflow: {err_msg}")
                st.markdown("**Possible fixes:**")
                st.markdown("- Run Streamlit from the StepBot folder: `cd StepBot && streamlit run streamlit_app.py`.")
                st.markdown("- If you see errors related to `torch` during startup, try enabling mock mode or run Streamlit in a clean virtual env without conflicting packages.")


if __name__ == "__main__":
    render_ui()
