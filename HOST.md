# Host contract

Records the current verification hosts. No destination host is selected, so host cutover stays blocked.

| Property | Local dev | CI runner |
|---|---|---|
| Sandbox/OS | Arch Linux on WSL2, kernel 6.6.87.2-microsoft-standard-WSL2 | `ubuntu-latest`, resolved to GitHub-hosted ubuntu-26.04 image 20261129.15.1, runner 2.338.2 |
| Target/ABI | x86_64-unknown-linux-gnu | x86_64 (amd64) |
| C compilers | clang 23.1.5, gcc 16.2.1 | Clang 21.1.8 (sanitize build), GNU 15.2.0 (test build) |
| clang-format / clang-tidy | 23.1.5 | 21.1.6 (apt, unpinned) |
| CMake / Ninja | 4.5.1 / 1.13.2 | CMake 4.5.1 (image readme) / ninja-build 1.13.2 (apt) |
| uv / Python | uv 0.12.5, Python 3.14.10 | uv 0.13.15 (astral-sh/setup-uv@v6) |
| Rust | stable rustc 1.100.0 (0ef1bc386, Arch package rust 1:1.100.0-1) and rustfmt 1.11.0 at /usr/bin; rustup nightly 787af2b8c 2026-08-25 first on PATH | rustc 1.100.1 / rustfmt 1.11.0 (image readme); no Rust gate |
| Permissions | local user | `contents: read` |

## Package origins

Python tools pinned via uvx from PyPI (ruff 0.17.6, mypy 2.4.1, pyright 1.1.414, pytest 9.2.0, hypothesis 6.170.17). CI apt packages and actions (checkout@v4, setup-uv@v6) are pinned by name/tag only, not by version or SHA.

## Temp outputs and state

build/ (test, sanitize) and caches (.*_cache, .hypothesis, __pycache__) are gitignored, disposable and need no migration. CI checks out clean; setup-uv attempts cache restoration (runs 49063200507 and 49063655585 logged a miss).

## Required checks and recovery

`scripts/verify pr` is the designated current verifier; it passed locally on this base and in CI run 49063200507 (GitHub's synthetic PR test merge 0094edc of PR #4 head baaa332 into ed06df8). Rollback runner: the existing CI `pr` job (strict required status check on main; zero approving reviews are required). Recovery: re-run `scripts/verify pr` from a clean checkout (rehearsed from a fresh clone of ed06df8 on 2026-12-13, exit 0).

## Unavailable

Mutation gate (`deep` exits 1); Rust gate in CI or scripts/verify; destination host; pinned apt/action identities.

## Known drift

Local clang-format/clang-tidy 23 vs CI 21; CI is authoritative for formatting.
