# Evolution roadmap

The accepted architecture remains the evaluation framework. All writable phases below require an applicable grant. The cumulative 50-line logical-task budget, independent ownership and verification apply across contributors and commits.

## Status on 2026-12-13

Verified `main` at `1a58ed056c9fcfd7eadfc622528278e6ab3264f3`. The current host contract, this roadmap, and the isolated Rust pilot are merged. Each reviewed head passed the required `pr` check. GitHub requires zero approving reviews, so the Sol and Luiz approvals are recorded separately. [Host contract PR #6](https://github.com/LzHFerreira/Engineering_Brain/pull/6) · [Roadmap PR #5](https://github.com/LzHFerreira/Engineering_Brain/pull/5) · [Rust pilot PR #4](https://github.com/LzHFerreira/Engineering_Brain/pull/4)

Phase 2's first slice is merged in PR #8. The Python reconciler passed all seven frozen cases and the local `fast` and `pr` gates. Both omission cases reported incomplete coverage despite equal partial digests. The committed-tree inventory decoder (PR #11) and sensitive-path classifier (PR #12) are merged. Milestone 3 is in progress: the stage-0 index decoder `decode_index` merged in PR #14, and the root-confined worktree entry reader `entry_token` lands in PR #16. Since 2026-12-14 Luiz has assigned Sol's planning and review role for this repository to Claude; PRs #12, #14 and #16 were reviewed that way, not by Sol. The remaining phase 2 slices are listed below. Rust integration waits for phase 2. Sol can plan phase 3 in parallel. Any automation with protected effects depends on phase 3. [Coverage reconciliation commit](https://github.com/LzHFerreira/Engineering_Brain/commit/c59167778765704345e5824f99f89c8f3836c8aa)

Remaining phase 2 slices, in order. Each slice gets its own frozen packet, separate RED, implementation and validation agents, and a draft PR. The frozen policy is `engineering-brain-primary-source-coverage-v1` (policy SHA-256 `3ab56735…f4c72bd`); its rules are quoted in each packet.

1. **S2b, worktree walk.** Enumerate the root without following links. Prune reserved and sensitive paths before any read; a tracked or staged sensitive path yields the redacted `""` blocker. Skip untracked generated paths (`.*_cache`, `.hypothesis`, `__pycache__`, `build`) but keep tracked ones. Mark nested repositories `unsupported`. Call `entry_token` per file. Also hash files in chunks so large files are not read whole (PR #16 review).
2. **S3, comparable content tokens.** Read base and index blob bytes with `git cat-file` (no filters) to produce `mode:sha256` tokens comparable with the worktree.
3. **S4, capture driver.** Run Git; require `HEAD` to equal the base at start and end; reject intent-to-add entries using `git status --porcelain=v2` (PR #14 review); take the mode from the index when `core.fileMode=false` (PR #16 review); compare before and after inventories; fail closed on errors; reconcile base to index and index to worktree.
4. **S5, qualification.** End-to-end fixtures for addition, edit, removal, staged-only, unsupported and failure cases. Update this roadmap. This closes milestones 3 and 4.

Slice sizing: the 50-line budget was exceeded with Luiz's approval for PRs #14 (57 lines) and #16 (139 lines); tests run about 1.5 times the source, so size packets accordingly.


## Milestone progress

Percentages count the equally weighted milestones listed within each phase. A milestone counts when merged or independently verified as stated. They are a progress snapshot, not an estimate of effort or time remaining. Phase 0 requires refresh whenever its inputs drift.

| Phase | Completion | Milestones |
|---|---:|---|
| 0. Baseline | 100% (2/2) | Done: primary revision and tree verified; companion revision and tree verified. Refresh on drift. |
| 1. Pilot behavior and verifier | 100% (2/2) | Done: C cases and controls frozen; independent normal and optimized pilot checks completed. |
| 2. Coverage evidence | 50% (2/4) | Done: reconciler merged in PR #8; committed-tree inventory and content classification merged in PRs #11 and #12. In progress: index/worktree capture (index decoder PR #14, worktree entry reader PR #16; walk, content tokens and capture driver remain) and failure handling; downstream evidence integration and end-to-end qualification. |
| 3. Protected-effect boundary | 0% (0/3) | Pending: grant and permission design; inert least-privilege enforcement trial; denial, replay and independent state verification. |
| 4. Host contract | 100% (2/2) | Done: current hosts and toolchain recorded in PR #6; clean-checkout recovery verified. |
| 5. Rust pilot | 100% (2/2) | Done: isolated implementation and tests merged in PR #4; dual-profile checks and negative controls verified. |
| 6. Rust integration | 0% (0/3) | Pending: consumer and compatibility decision; build, CI and contract design; authorized parallel parity verification and integration. |
| 7. C retirement | 0% (0/3) | Pending: consumer and mechanism inventory; assurance and rollback disposition; authorized retirement and verification. |
| 8. Companion-mediated effects | 0% (0/3) | Pending: coverage and runner prerequisites; independently enforced bounded effect; degradation and interruption verification. |
| 9. Host cutover | 0% (0/3) | Pending: destination selection and contract; parallel verification and recovery rehearsal; authorized activation and rollback record. |

Overall milestone completion is 37% (10/27), with equal weight per listed milestone. It is not a measure of engineering effort.

```mermaid
flowchart LR
    B[0 Canonical baseline] --> O[1 Freeze behavior and verifier]
    B --> E[2 Coverage evidence]
    B --> A[3 Protected-effect boundary]
    B --> H[4 Host contract]
    O --> P[5 Isolated Rust pilot]
    E -. independent whole-source evidence .-> P
    H -. current runner prerequisites .-> P
    P --> I[6 Integrate reviewed Rust behavior]
    E --> I
    I --> R[7 Retire reviewed legacy mechanisms]
    A --> C[8 Companion-mediated effects]
    E --> C
    H --> C
    H --> M[9 Separate host cutover]
    M -. regression evidence .-> B
```

| Increment and dependency | Bounded objective | Acceptance, required returned evidence, stop and rollback |
|---|---|---|
| 0. Refresh baseline, primary verified | Refresh the primary and companion refs, existing contracts, active host and accepted direction before dependent work. | Record exact trees, current gate and approval observations, scope and unknowns. Refresh on drift. |
| 1. Freeze behavior and verifier, complete for phase 5 | The five C cases, known-wrong controls, toolchain and independent roles were frozen for the pilot. The C reference cases passed in both profiles with assertions active. | Require the oracle to invoke the parser in both profiles. `-DNDEBUG` removes the legacy test assertions. Get a separate grant for any needed change to the C test oracle. |
| 2. Clarify repo coverage, first slice merged | The frozen scope defines the primary and companion revisions, candidate manifest, and how to treat tracked and untracked files, exclusions, unsupported artifacts and read failures. The first slice reconciles independently supplied inventories. | Qualify the Git and worktree inventory producer against addition, edit, removal, unsupported and failure fixtures. Surface incomplete coverage even when a partial digest is unchanged. Preserve sensitive exclusions and protocol semantics. Roll back or regenerate derived records. |
| 3. Evaluate protected-effect boundary, planning after 0 | Sol must identify the grant issuer, command owner, exclusive permission boundary and one inert target before delegation. Keep delegated publishing outside the trial. | Deny absent, stale, malformed, mismatched and revoked approvals before the effect. Bind grants to the actor, operation, target and revision. Define replay handling, verify target state independently and withhold the capability if prevention is unproven. |
| 4. Define host contract, current hosts recorded | `HOST.md` records the current hosts, toolchains, permissions, disposable outputs and clean-checkout recovery. | The current verifier supports phase 5. Selecting and verifying a destination remains a prerequisite for phase 9. |
| 5. Safe Rust pilot, merged | Two additive files expose `key_len(&str) -> Option<usize>` and its independent test. Git and the candidate manifest identified the full patch. Luiz accepted the managed review sandbox as the protected verification runner for this pilot. | All five frozen cases passed and all three known-wrong variants failed on stable and nightly `rustc` in both profiles with `-D warnings`. The crate forbids unsafe code and has no third-party dependencies. C and its gates remain in place. Rust verification is local. |
| 6. Integration decision, planning after 5 and dependent on phase 2 evidence | Confirm actual consumers and decide C ABI and input compatibility, including `Option<usize>` versus `long`/`-1`, non-UTF-8 bytes and NUL handling. Choose the supported Rust toolchain, build and CI path, formatting and lint checks before delegation. | Verify current and proposed paths in parallel with active normal and optimized parity tests. Keep the C source, build and gates available for rollback. Activation requires independent review and a separate grant. |
| 7. Retire obsolete C mechanisms, after 6 | Remove only documented orphaned C code, C-only gates and provisioning, with explicit assurance disposition per mechanism. | Compare actual gate lists, package/dependency graph, release/rollback and consumer verification. Stop if an obligation or consumer is unaccounted. Retain the verified rollback identity and its provisioning. Native transitive components have their own decisions. |
| 8. Enable companion-mediated protected effects, after 2, 3 and runner prerequisites in 4 | Demonstrate coverage, exact revision and safe enforcement external to the current packet tool. Scope one effect and record bounded failure behavior. | Require independent authority and confinement evidence. Deliberate safe-degradation and interruption checks preserve surviving read-only capabilities. Disable the effect on failed proof. |
| 9. Host cutover, after 4 and all mechanisms used on the destination | Authorized parallel verification, state/recovery agreement and activation record for chosen target. | Match identity, behavior, required gates and denial guarantees on the destination. Rehearse rollback. A failed capability leaves prior approved operation or explicit abstention. |

## C-specific retirement criteria

| Mechanism to retire | Required replacement or decision |
|---|---|
| `kv.c`, `kv.h` and C test/target | Confirm consumer owners and dependency search. Retain current observable domain and results through an independent dual-profile corpus. Decide legacy ABI/build target compatibility explicitly. Preserve reviewed rollback source identity. |
| CTest and assertion-based oracle | Preserve observed behavior and prove active negative tests in normal and optimized candidate profiles. Exact source and actual invocation must be captured. Where C remains part of a verification claim, its relevant tests must still provide that claim. |
| Strict C compiler warnings, Clang formatting, static analyzer | Keep while C remains subject to the change. Demonstrate reviewed Rust compiler safety/lint/format checks on the new production path. Map any meaningful analyzer obligation separately. |
| ASan/UBSan and risk-triggered C gates | Keep required gates until authorized disposition. Relate justified safe Rust and the actual native/FFI exposure to prior risk obligations. Prove continued coverage where residual native risk remains. Any exemption or gate change requires explicit authority. |
| CMake/Ninja, fixed C build directories and CI packages | Check surviving consumers and runner jobs. Record exact dependency/toolchain changes. Remove only unused surfaces. Continue required C and Python support on fallback until a tested rollback no longer needs it. |

**Stress and recovery.** Start with optimized build × known-wrong behavior, unknown source artifact × equal partial digest, and tool outage × partial receipt. Run scoped controls in disposable resources. Preserve the minimized counterexample, which assumption failed, what capability survived and the evidence required for recovery. Promote a new check only after its oracle and failure semantics are independently reviewed.
