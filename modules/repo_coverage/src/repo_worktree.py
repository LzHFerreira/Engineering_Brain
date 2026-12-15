import errno
import hashlib
import os
import stat
from pathlib import Path

from repo_policy import sensitive_path


def _open_parent(root: Path, dirs: list[str]) -> int:
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
    try:
        for part in dirs:
            nxt = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = nxt
        return fd
    except BaseException:
        os.close(fd)
        raise


def _token_at(dirfd: int, name: str) -> tuple[str | None, str | None]:
    before = os.stat(name, dir_fd=dirfd, follow_symlinks=False)
    if not stat.S_ISREG(before.st_mode):
        return None, "unsupported"
    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=dirfd)
    with os.fdopen(fd, "rb") as f:
        now = os.fstat(fd)
        if (now.st_dev, now.st_ino) != (before.st_dev, before.st_ino):
            return None, "read_error"
        data = f.read()
    if b"\x00" in data:
        return None, "unsupported"
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return None, "unsupported"
    mode = "100755" if before.st_mode & 0o100 else "100644"
    return f"{mode}:{hashlib.sha256(data).hexdigest()}", None


def entry_token(root: Path, rel: str) -> tuple[str | None, str | None]:
    *dirs, name = rel.split("/")
    if any(p in ("", ".", "..") for p in dirs + [name]):
        raise ValueError("invalid worktree path")
    if sensitive_path(rel):
        return None, "sensitive_exclusion"
    try:
        dirfd = _open_parent(root, dirs)
        try:
            return _token_at(dirfd, name)
        finally:
            os.close(dirfd)
    except OSError as err:
        bad = err.errno in (errno.ELOOP, errno.ENOTDIR)
        return None, "unsupported" if bad else "read_error"
