HUMAN = "human"
RETRIEVE = "retrieve"
RESOLVE = "resolve"
END_NODE = "__end__"

def route_after_triage(state: dict) -> str:
    if state.get("needs_human", False):
        return HUMAN
    return RETRIEVE

def route_after_retrieve(state: dict) -> str:
    chunks = state.get("retrieved_chunks", [])      # may be missing or None
    if not chunks:
        return HUMAN
    return RESOLVE

def route_after_resolve(state: dict) -> str:
    if state.get("needs_human", False):
        return HUMAN
    return END_NODE
