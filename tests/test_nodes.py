from types import SimpleNamespace

from api.triage import TriageResult
from graph.nodes import retrieve_node, triage_node
from graph.state import TicketState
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