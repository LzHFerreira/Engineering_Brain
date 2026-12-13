import re

REC = re.compile(r"(?s)(100644|100755|120000|160000) (\w+) ([0-9a-f]{40})\t(.*)")
Result = tuple[dict[str, str], dict[str, str]]


def decode_tree(raw: bytes, denied: frozenset[str]) -> Result:
    if raw and not raw.endswith(b"\x00"):
        raise ValueError("truncated tree")
    objects, blockers, seen = dict[str, str](), dict[str, str](), set[str]()
    for rec in raw.split(b"\x00")[:-1]:
        m = REC.fullmatch(rec.decode("utf-8", "surrogateescape"))
        if not m or m[2] != ("commit" if m[1] == "160000" else "blob"):
            raise ValueError("invalid tree record")
        if m[4] in seen or {"", ".", ".."} & set(m[4].split("/")):
            raise ValueError("invalid tree path")
        seen.add(m[4])
        if m[4] in denied:
            blockers[""] = "sensitive_exclusion"
        elif m[1] in ("120000", "160000"):
            blockers[m[4]] = "unsupported"
        else:
            objects[m[4]] = f"{m[1]}:{m[3]}"
    return objects, blockers
