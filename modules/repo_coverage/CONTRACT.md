# repo_coverage contract
- `reconcile(base, observed, reported, blockers) -> (complete, changes, gaps)`: pure, no I/O; `complete` is true only when `gaps` is empty.
- Blocked paths are copied to `gaps` with no inferred change; missing or mismatched claims become gaps.
- Manifest producer and downstream gate remain future work.
- `decode_tree(raw, denied) -> (objects, blockers)`: pure, no I/O; parses NUL-terminated `git ls-tree -z` metadata into `mode:oid` objects, `unsupported` blockers, or a redacted `sensitive_exclusion` blocker.
- `decode_index(raw, denied) -> (objects, blockers)`: pure, no I/O; decodes stage-0 `git ls-files --stage -z` records as `decode_tree` does, and any nonzero stage raises a path-free `ValueError`; it cannot distinguish intent-to-add entries (`git add -N`, stage-0 empty-blob records), so the capture driver must reject them using porcelain v2 before trusting the index.
- `sensitive_path(path) -> bool`: pure, no I/O, classifies a repo-relative path, case-insensitively and at any depth, against the frozen Phase 2 sensitive exclusion policy and cannot certify a repository is secret-free.
