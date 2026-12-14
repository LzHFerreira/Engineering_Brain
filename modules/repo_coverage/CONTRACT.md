# repo_coverage contract
- `reconcile(base, observed, reported, blockers) -> (complete, changes, gaps)`: pure, no I/O; `complete` is true only when `gaps` is empty.
- Blocked paths are copied to `gaps` with no inferred change; missing or mismatched claims become gaps.
- Manifest producer and downstream gate remain future work.
- `decode_tree(raw, denied) -> (objects, blockers)`: pure, no I/O; parses NUL-terminated `git ls-tree -z` metadata into `mode:oid` objects, `unsupported` blockers, or a redacted `sensitive_exclusion` blocker.
- `sensitive_path(path) -> bool`: pure, no I/O, classifies a repo-relative path, case-insensitively and at any depth, against the frozen Phase 2 sensitive exclusion policy and cannot certify a repository is secret-free.
