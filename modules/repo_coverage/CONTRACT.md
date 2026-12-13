# repo_coverage contract
- `reconcile(base, observed, reported, blockers) -> (complete, changes, gaps)`: pure, no I/O; `complete` is true only when `gaps` is empty.
- Blocked paths are copied to `gaps` with no inferred change; missing or mismatched claims become gaps.
- Manifest producer and downstream gate remain future work.
