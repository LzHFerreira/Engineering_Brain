import os
import subprocess

import pytest
from repo_inventory import decode_index, decode_tree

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


ENTRIES = [("a", "100644"), ("r", "100755"), ("l", "120000"), ("s", "160000")]
KIND = {"160000": "commit"}
BAD = [f"100644 {OID} {s}\tf\x00".encode() for s in "123"]
BAD += [b"100644 zz 0\tf\x00", f"100644 {OID} 0\tf".encode()]
BAD += [f"100644 {OID}\t 0\tfile\x00".encode(), f"100644 blob {OID}\tpath\x00".encode()]


def test_stage0_matches_tree():
    raw = b"".join(f"{m} {OID} 0\t{p}\x00".encode() for p, m in ENTRIES)
    tree = b"".join(rec(p, m, KIND.get(m, "blob")) for p, m in ENTRIES)
    raw += f"100644 {OID} 0\tc\x00".encode()
    tree += rec("c")
    assert decode_index(raw, frozenset({"c"})) == decode_tree(tree, frozenset({"c"}))


@pytest.mark.parametrize("raw", BAD)
def test_unmerged_or_truncated_raises(raw):
    with pytest.raises(ValueError):
        decode_index(raw, frozenset())


def test_real_repo_index_matches_head(tmp_path):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env |= {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1"}
    kw = {"cwd": tmp_path, "capture_output": True, "env": env}

    def git(*args):
        return subprocess.run(["git", *args], check=True, **kw).stdout

    git("init", "-q")
    for n in ("a.txt", "r.sh"):
        (tmp_path / n).write_text(n)
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "c")
    index = decode_index(git("ls-files", "--stage", "-z"), frozenset())
    tree = decode_tree(git("ls-tree", "-r", "-z", "HEAD"), frozenset())
    assert index == tree
