from api.triage import triage_ticket
from graph.state import TicketState
from rag.retrieve import retrieve

LOW_CONFIDENCE = 0.6
TOP_K = 3

def triage_node(state: TicketState, runnable) -> dict:
    try:
        result = triage_ticket(state["ticket"], runnable)
        needs_human = result.confidence < LOW_CONFIDENCE or result.severity == "critical"
        return {"triage": result, "needs_human": needs_human}
    except Exception as exc:
        return {"error": [str(exc)], "needs_human": True}
    

def retrieve_node(state: TicketState, store) -> dict:
    try:
        ids = retrieve(store, state["ticket"].description, TOP_K)
        return {"retrieved_chunks": ids} # The list holds the runbook ids
    except Exception as exc:
        return {"error": [str(exc)], "needs_human": True}
