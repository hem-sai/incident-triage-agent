from api.triage import triage_ticket
from graph.state import TicketState

LOW_CONFIDENCE = 0.6

def triage_node(state: TicketState, runnable) -> dict:
    try:
        result = triage_ticket(state["ticket"], runnable)
        needs_human = result.confidence < LOW_CONFIDENCE or result.severity == "critical"
        return {"triage": result, "needs_human": needs_human}
    except Exception as exc:
        return {"error": [str(exc)], "needs_human": True}
