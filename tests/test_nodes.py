from types import SimpleNamespace

from api.triage import TriageResult
from graph.nodes import resolve_node, retrieve_node, triage_node
from graph.state import Resolution, TicketState
from tests.test_state import build_state


def assert_keys_are_state_fields(out: dict) -> None:
    assert set(out) <= set(TicketState.__annotations__)


class FakeRunnable:
    def __init__(self, result): 
        self.result = result

    def invoke(self, messages):
        # return the stored result
        return self.result

def test_normal_ticket_does_not_need_human():
    fake_result = TriageResult(category="network", severity="low", confidence=0.9)
    out = triage_node(build_state(), FakeRunnable(fake_result))

    assert out["needs_human"] is False
    assert out["triage"] == fake_result
    assert_keys_are_state_fields(out)

def test_ticket_less_confidence():
    fake_result = TriageResult(category="network", severity="low", confidence=0.4)
    out = triage_node(build_state(), FakeRunnable(fake_result))

    assert out["needs_human"] is True
    assert out["triage"] == fake_result
    assert_keys_are_state_fields(out)

def test_ticket_critical_severity():
    fake_result = TriageResult(category="network", severity="critical", confidence=0.9)
    out = triage_node(build_state(), FakeRunnable(fake_result))

    assert out["needs_human"] is True
    assert out["triage"] == fake_result
    assert_keys_are_state_fields(out)

class FakeStore:
    def __init__(self, ids):
        self.ids = ids
    
    def similarity_search(self, question, k):
        # one SimpleNamespace(metadata={"runbook_id": ...}) per id
        return [SimpleNamespace(metadata={"runbook_id": rid}) for rid in self.ids[:k]]

class BrokenStore:
    def similarity_search(self, question, k):
        raise ValueError("Simulated store failure")

def test_retrieve_node_normal():
    fake_store = FakeStore(ids=["r1", "r2", "r2", "r3", "r4"])
    out = retrieve_node(build_state(), fake_store)

    assert out["retrieved_chunks"] == ["r1", "r2", "r3"]
    assert_keys_are_state_fields(out)

def test_retrieve_node_failure():
    broken_store = BrokenStore()
    out = retrieve_node(build_state(), broken_store)

    assert out["error"] == ["Simulated store failure"]
    assert out["needs_human"] is True
    assert_keys_are_state_fields(out)

def test_triage_node_failure():
    class BrokenRunnable:
        def invoke(self, messages):
            raise RuntimeError("Simulated triage failure")

    broken_runnable = BrokenRunnable()
    out = triage_node(build_state(), broken_runnable)

    assert out["error"] == ["Simulated triage failure"]
    assert out["needs_human"] is True
    assert_keys_are_state_fields(out)


def test_resolve_node_normal():
    fake_result = Resolution(steps=["restart the router"], 
                             cited_runbook_ids=["RB-001"], confidence=0.9)
    fake_runnable = FakeRunnable(fake_result)
    state = build_state()
    state["retrieved_chunks"] = ["RB-001"]
    runbooks = {"RB-001": "text"}

    out = resolve_node(state, fake_runnable, runbooks)

    assert out["resolution"] == fake_result
    assert set(out) == {"resolution"}
    assert_keys_are_state_fields(out)

def test_resolve_node_low_confidence():
    fake_result = Resolution(steps=["restart the router"], 
                             cited_runbook_ids=["RB-001"], confidence=0.4)
    fake_runnable = FakeRunnable(fake_result)
    state = build_state()
    state["retrieved_chunks"] = ["RB-001"]
    runbooks = {"RB-001": "text"}

    out = resolve_node(state, fake_runnable, runbooks)

    assert out["resolution"] == fake_result
    assert set(out) == {"resolution", "needs_human"}
    assert out["needs_human"] is True
    assert_keys_are_state_fields(out)

def test_resolve_node_no_chunks():
    class MustNotBeCalled:
        def invoke(self, messages):
            raise AssertionError("model was called with no runbooks")

    state = build_state()
    state["retrieved_chunks"] = []

    out = resolve_node(state, MustNotBeCalled(), {})

    assert out == {"needs_human": True}
    assert_keys_are_state_fields(out)


def test_resolve_node_error():
    class BrokenRunnable:
        def invoke(self, messages):
            raise RuntimeError("Simulated resolve failure")

    state = build_state()
    state["retrieved_chunks"] = ["RB-001"]

    out = resolve_node(state, BrokenRunnable(), {"RB-001": "text"})

    assert out["error"] == ["Simulated resolve failure"]
    assert out["needs_human"] is True
    assert set(out) == {"error", "needs_human"}
    assert_keys_are_state_fields(out)


def test_resolve_node_missing_runbook():
    fake_result = Resolution(steps=["restart the router"], 
                             cited_runbook_ids=["RB-001"], confidence=0.9)
    state = build_state()
    state["retrieved_chunks"] = ["RB-999"]          # id not in runbooks

    out = resolve_node(state, FakeRunnable(fake_result), {"RB-001": "text"})

    assert len(out["error"]) == 1                    # the KeyError, caught
    assert out["needs_human"] is True
    assert "resolution" not in out
    assert_keys_are_state_fields(out)