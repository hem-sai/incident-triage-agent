from api.triage import TriageResult
from graph.nodes import triage_node
from tests.test_state import build_state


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
    assert set(out) == {"triage", "needs_human"}

def test_ticket_less_confidence():
    fake_result = TriageResult(category="network", severity="low", confidence=0.4)
    out = triage_node(build_state(), FakeRunnable(fake_result))

    assert out["needs_human"] is True
    assert out["triage"] == fake_result
    assert set(out) == {"triage", "needs_human"}

def test_ticket_critical_severity():
    fake_result = TriageResult(category="network", severity="critical", confidence=0.9)
    out = triage_node(build_state(), FakeRunnable(fake_result))

    assert out["needs_human"] is True
    assert out["triage"] == fake_result
    assert set(out) == {"triage", "needs_human"}
