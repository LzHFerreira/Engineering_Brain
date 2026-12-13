ROOTS = {".git", ".aws", ".codex", ".agents"}
NAMES = ".env credentials credentials.json id_dsa id_ecdsa id_ed25519 id_rsa"
SUFFIXES = (".key", ".pem", ".p12", ".pfx")


def sensitive_path(path: str) -> bool:
    parts = path.split("/")
    name = parts[-1]
    hit = parts[0] in ROOTS or name in NAMES.split() or name.startswith(".env.")
    return hit or name.lower().endswith(SUFFIXES)
