import json
import operator
from pathlib import Path

from api.models import Ticket
from graph.state import TicketState


def build_state() -> TicketState:
    path = Path(__file__).parent / "data" / "sample_tickets.json"
    first_ticket_dict = json.loads(path.read_text())[0]
    ticket = Ticket.model_validate(first_ticket_dict)
    return {
        "ticket": ticket,
        "triage": None,
        "retrieved_chunks": None,
        "resolution": None,
        "needs_human": False,
        "error": [],
    }

def test_state_has_the_six_keys():
    state = build_state()
    # compare set(state) with set(TicketState.__annotations__)
    assert set(state) == set(TicketState.__annotations__)


def test_error_field_appends():
    # TicketState.__annotations__["error"] is an Annotated[...] object.
    # Its extras live in .__metadata__ (a tuple). Is operator.add inside it?
    check = TicketState.__annotations__["error"]
    assert operator.add in check.__metadata__