import hashlib
import os

import pytest
from repo_worktree import entry_token


def digest(data: bytes, mode: str = "100644") -> str:
    return f"{mode}:{hashlib.sha256(data).hexdigest()}"


@pytest.mark.parametrize(
    "name, data", [("a.txt", b"hi\n"), ("LICENSE", b"x"), ("empty", b"")]
)
def test_regular_file_token(tmp_path, name, data):
    (tmp_path / name).write_bytes(data)
    assert entry_token(tmp_path, name) == (digest(data), None)


def test_executable_file_token(tmp_path):
    (tmp_path / "run").write_bytes(b"#!/bin/sh\n")
    os.chmod(tmp_path / "run", 0o755)
    assert entry_token(tmp_path, "run") == (digest(b"#!/bin/sh\n", "100755"), None)


@pytest.mark.parametrize("data", [b"a\x00b", b"\xff\xfe"])
def test_binary_file_unsupported(tmp_path, data):
    (tmp_path / "f").write_bytes(data)
    assert entry_token(tmp_path, "f") == (None, "unsupported")


def test_links_and_special_entries_unsupported(tmp_path):
    (tmp_path / "real").write_text("x")
    (tmp_path / "dir").mkdir()
    (tmp_path / "dir" / "f").write_text("x")
    os.symlink(tmp_path / "real", tmp_path / "link")
    os.symlink(tmp_path / "dir", tmp_path / "linkdir")
    os.mkfifo(tmp_path / "fifo")
    for rel in ("link", "linkdir/f", "fifo", "dir"):
        assert entry_token(tmp_path, rel) == (None, "unsupported"), rel


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads mode 000 files")
def test_unreadable_file_read_error(tmp_path):
    (tmp_path / "f").write_text("x")
    os.chmod(tmp_path / "f", 0)
    assert entry_token(tmp_path, "f") == (None, "read_error")


@pytest.mark.parametrize("rel", [".env", "keys/x.pem", ".env.local", "id_rsa"])
def test_sensitive_path_excluded(tmp_path, rel):
    assert entry_token(tmp_path, rel) == (None, "sensitive_exclusion")


@pytest.mark.parametrize("rel", ["", ".", "..", "../x", "/x", "a//b", "a/./b"])
def test_invalid_rel_raises(tmp_path, rel):
    with pytest.raises(ValueError):
        entry_token(tmp_path, rel)


def test_swap_after_ancestor_check_is_not_outside(tmp_path, monkeypatch):
    root, out, hit = tmp_path / "root", tmp_path / "out", []
    for d, data in ((root / "keep", b"INSIDE"), (out, b"OUTSIDE")):
        d.mkdir(parents=True)
        (d / "g.txt").write_bytes(data)

    def hook(fn):
        def run(p, *a, **kw):
            r = fn(p, *a, **kw)
            if not hit and str(p).endswith("keep"):
                hit.append(p)
                os.rename(root / "keep", root / "moved")
                os.symlink(out, root / "keep")
            return r

        return run

    for name in ("lstat", "stat", "open"):
        monkeypatch.setattr(os, name, hook(getattr(os, name)))
    outside = f"100644:{hashlib.sha256(b'OUTSIDE').hexdigest()}"
    assert entry_token(root, "keep/g.txt")[0] != outside
