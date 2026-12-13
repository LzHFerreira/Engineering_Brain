import pytest
from repo_coverage import reconcile

ROWS = [
    ({}, {"a": "1"}, {"a": "1"}, {}, (True, {"a": (None, "1")}, {})),
    ({"a": "1"}, {"a": "2"}, {"a": "2"}, {}, (True, {"a": ("1", "2")}, {})),
    ({"a": "1"}, {}, {"a": None}, {}, (True, {"a": ("1", None)}, {})),
    ({}, {}, {}, {"s": "unsupported"}, (False, {}, {"s": "unsupported"})),
    ({"a": "1"}, {}, {}, {"a": "read_error"}, (False, {}, {"a": "read_error"})),
    ({"x": "1"}, {"x": "1"}, {}, {}, (False, {}, {"x": "missing"})),
    ({"x": "1"}, {"x": "2"}, {}, {}, (False, {"x": ("1", "2")}, {"x": "missing"})),
]


@pytest.mark.parametrize("base, observed, reported, blockers, expected", ROWS)
def test_rows(base, observed, reported, blockers, expected):
    k = {"k": "1"}
    got = reconcile({**base, **k}, {**observed, **k}, {**reported, **k}, blockers)
    assert got == expected
