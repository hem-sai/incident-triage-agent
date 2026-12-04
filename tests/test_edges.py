import pytest

from graph.edges import (
    END_NODE,
    HUMAN,
    RESOLVE,
    RETRIEVE,
    route_after_resolve,
    route_after_retrieve,
    route_after_triage,
)


@pytest.mark.parametrize("state, expected", [
    ({"needs_human": True}, HUMAN),
    ({"needs_human": False}, RETRIEVE),
    ({}, RETRIEVE),
])
def test_route_after_triage(state, expected):
    assert route_after_triage(state) == expected

@pytest.mark.parametrize("state, expected", [
    ({"retrieved_chunks": []}, HUMAN),
    ({"retrieved_chunks": ["This a useful chunk", "This is great chunk"]}, RESOLVE),
    ({}, HUMAN),
])
def test_route_after_retrieve(state, expected):
    assert route_after_retrieve(state) == expected

@pytest.mark.parametrize("state, expected", [
    ({"needs_human": True}, HUMAN),
    ({"needs_human": False}, END_NODE),
    ({}, END_NODE),
])
def test_route_after_resolve(state, expected):
    assert route_after_resolve(state) == expected
