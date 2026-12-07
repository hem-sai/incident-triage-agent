from functools import partial

from langgraph.graph import END, START, StateGraph

from graph.edges import (
    HUMAN,
    RESOLVE,
    RETRIEVE,
    route_after_resolve,
    route_after_retrieve,
    route_after_triage,
)
from graph.nodes import resolve_node, retrieve_node, triage_node
from graph.state import TicketState

TRIAGE = "triage"


def human_placeholder(state: TicketState) -> dict:
    return {}  # changes nothing for now


def build_graph(runnable_triage, store, runnable_resolve, runbooks, checkpointer=None):
    graph = StateGraph(TicketState)
    # Node names come from constants, so they always match the strings the edge functions return.
    graph.add_node(TRIAGE, partial(triage_node, runnable=runnable_triage))
    graph.add_node(RETRIEVE, partial(retrieve_node, vector_store=store))
    graph.add_node(RESOLVE, partial(resolve_node, runnable=runnable_resolve, runbooks=runbooks))
    graph.add_node(HUMAN, human_placeholder)

    graph.add_edge(START, TRIAGE)
    graph.add_conditional_edges(TRIAGE, route_after_triage)
    graph.add_conditional_edges(RETRIEVE, route_after_retrieve)
    graph.add_conditional_edges(RESOLVE, route_after_resolve)
    graph.add_edge(HUMAN, END)
    return graph.compile(checkpointer=checkpointer)
