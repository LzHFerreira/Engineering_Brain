import pytest
from repo_inventory import decode_tree

OID = "a" * 40
PATHS = ["LICENSE", "scripts/verify", "name\twith\ncontrols.rs", "binary.dat"]
MODES = {p: "100755" if p == "scripts/verify" else "100644" for p in PATHS}


def rec(path: str, mode: str = "100644", kind: str = "blob") -> bytes:
    return f"{mode} {kind} {OID}\t{path}\x00".encode()


def test_frozen_rows():
    raw = b"".join(rec(p, MODES[p]) for p in PATHS)
    want = {p: f"{MODES[p]}:{OID}" for p in PATHS}
    assert decode_tree(raw, frozenset()) == (want, {})
    raw = rec("submodule", "160000", "commit") + rec("symlink", "120000")
    blockers = {"submodule": "unsupported", "symlink": "unsupported"}
    assert decode_tree(raw, frozenset()) == ({}, blockers)
    raw, denied = rec("credentials.json"), frozenset({"credentials.json"})
    assert decode_tree(raw, denied) == ({}, {"": "sensitive_exclusion"})
    for raw in [rec("f.py")[:-1], rec("same") * 2, rec("../outside")]:
        with pytest.raises(ValueError):
            decode_tree(raw, frozenset())
