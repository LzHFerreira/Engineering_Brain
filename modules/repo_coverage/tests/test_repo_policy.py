import pytest
from repo_policy import sensitive_path

TRUE_PATHS = [
    ".git/config",
    ".aws/credentials",
    "dir/credentials.json",
    "a/.env.production",
    "id_rsa",
    "folder/cert.PEM",
    "keys/token.p12",
    "sub/.git/config",
    "a/.codex/auth.json",
    "nested/.aws/config",
    ".ENV",
    "ID_RSA",
]
FALSE_PATHS = [
    "src/main.py",
    "docs/.github.md",
    "folder/.gitignore",
    "build/output.bin",
    "directory/credentials.json.backup",
    "dir/.aws-notes",
    "notes.pem.txt",
]


@pytest.mark.parametrize("path", TRUE_PATHS)
def test_sensitive_fixtures_are_true(path):
    assert sensitive_path(path) is True


@pytest.mark.parametrize("path", FALSE_PATHS)
def test_ordinary_fixtures_are_false(path):
    assert sensitive_path(path) is False
