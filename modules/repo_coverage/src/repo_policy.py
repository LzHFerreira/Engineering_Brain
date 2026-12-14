ROOTS = {".git", ".aws", ".codex", ".agents"}
NAMES = ".env credentials credentials.json id_dsa id_ecdsa id_ed25519 id_rsa"
SUFFIXES = (".key", ".pem", ".p12", ".pfx")


def sensitive_path(path: str) -> bool:
    parts = path.lower().split("/")
    name = parts[-1]
    hit = bool(ROOTS & set(parts)) or name in NAMES.split()
    return hit or name.startswith(".env.") or name.endswith(SUFFIXES)
