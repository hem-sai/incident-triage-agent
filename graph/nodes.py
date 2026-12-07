from langchain_core.messages import HumanMessage, SystemMessage

from api.triage import triage_ticket
from graph.state import TicketState
from rag.retrieve import retrieve

LOW_CONFIDENCE = 0.6
TOP_K = 3

RESOLVE_SYSTEM_PROMPT = (
    "You fix IT support tickets using ONLY the runbooks given.\n"
    "Based on the provided information from the runbooks\n"
    "create the resolution steps in order for the customer\n"
    "cite the runbook ids that you have used for the resolution steps\n" 
    "provide the confidence of the resolution steps between 0 to 1"
    "if the runbooks do not cover the ticket, use a low confidence."
)

def triage_node(state: TicketState, runnable) -> dict:
    try:
        result = triage_ticket(state["ticket"], runnable)
        needs_human = result.confidence < LOW_CONFIDENCE or result.severity == "critical"
        return {"triage": result, "needs_human": needs_human}
    except Exception as exc:
        return {"error": [str(exc)], "needs_human": True}
    

def retrieve_node(state: TicketState, vector_store) -> dict:
    # The parameter is NOT called `store`: 
    # LangGraph injects its own `store` into nodes with that name.
    try:
        ids = retrieve(vector_store, state["ticket"].description, TOP_K)
        return {"retrieved_chunks": ids} # The list holds the runbook ids
    except Exception as exc:
        return {"error": [str(exc)], "needs_human": True}
    

def resolve_node(state: TicketState, runnable, runbooks: dict[str, str]) -> dict:
    try:
        ids = state["retrieved_chunks"]
        if not ids:
            return {"needs_human": True}
        runbook_text = "\n\n".join(f"[{rid}]\n{runbooks[rid]}" for rid in ids)
        human_message = (
            f"Ticket description: {state['ticket'].description}\n\n"
            f"Information from runbooks:\n{runbook_text}"
            )
        messages = [
            SystemMessage(content=RESOLVE_SYSTEM_PROMPT),
            HumanMessage(content=human_message),
        ]
        result = runnable.invoke(messages)
        out = {"resolution": result}
        if result.confidence < LOW_CONFIDENCE:
            out["needs_human"] = True
        return out
    except Exception as exc:
        return {"error": [str(exc)], "needs_human": True}