def reconcile(
    base: dict[str, str],
    observed: dict[str, str],
    reported: dict[str, str | None],
    blockers: dict[str, str],
) -> tuple[bool, dict[str, tuple[str | None, str | None]], dict[str, str]]:
    changes: dict[str, tuple[str | None, str | None]] = {}
    gaps = dict(blockers)
    paths = (base.keys() | observed.keys() | reported.keys()) - blockers.keys()
    for path in sorted(paths):
        old, new = base.get(path), observed.get(path)
        if old != new:
            changes[path] = (old, new)
        if path not in reported:
            gaps[path] = "missing"
        elif reported[path] != new or (old, new, reported[path]) == (None, None, None):
            gaps[path] = "mismatch"
    return not gaps, changes, gaps
