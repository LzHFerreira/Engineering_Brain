# Evolution roadmap

The accepted architecture remains the evaluation framework. All writable phases below require an applicable grant. The cumulative 50-line logical-task budget, independent ownership and verification apply across contributors and commits.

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

The pilot uses an independently checked Git baseline and candidate manifest to satisfy its evidence needs while general coverage tooling is pending. It requires suitable current tools and external isolation. It does not depend on a future destination or mechanically authorizing the companion. Any automation with protected effects depends on phase 3.

| Increment and dependency | Bounded objective | Acceptance, required returned evidence, stop and rollback |
|---|---|---|
| 0. Refresh baseline, observed | Verify primary/companion refs, existing contracts, active host and accepted direction. | Record exact trees, current gate and approval observations, scope and unknowns. Refresh on drift. |
| 1. Freeze behavior and verifier, after 0 | Review the C contract and observed reference cases. Approve the expected values, known-wrong controls, host toolchain and independent roles. Confirm the risk tier. | Require an oracle that really invokes the parser in both profiles, frozen fixture and command identity, and valid legacy inputs. Stop on contradiction or missing required checks. If optimized CTest itself is needed as an oracle, obtain separate authority for the smallest temporary correction. |
| 2. Clarify repo coverage, after 0 | Reconcile one Git revision and one candidate manifest. Then improve how omissions reach task evidence when scoped and approved. | Compare addition, edit, removal, unsupported and failure fixtures and confirm the subject and status change appropriately. Preserve sensitive exclusions and current protocol semantics until a reviewed decision. Reject derived-only claims. Roll back or regenerate derived records. |
| 3. Evaluate protected-effect boundary, after 0 | Establish independent grant, command ownership and exclusive permission boundary. Test an inert target with least privilege and no delegated publish path. | Require absent, stale, malformed, mismatched and revoked approvals to deny before the effect. Verify target state independently, record replay considerations and exclude ordinary post-execution evidence from prevention claims. Withhold the capability on failure. |
| 4. Define host contract, after 0 | Record current sandbox, toolchain, target/ABI, permissions, temp outputs, package origins and state portability. Define destination only when selected. | Reproduce required checks with exact identities, explicit unavailable states, rollback runner and recovery. Missing destination evidence blocks cutover, while the designated current verifier can support phase 5. |
| 5. Safe Rust pilot, after 1 and phase 2/4 prerequisites for this scope | Two additive files, one function, independent test, approved protected runner. Compile directly with rustc for this experiment. Retain C and existing gates. | Compare frozen cases, reject wrong logic in normal and optimized profiles, show safe API and no unsafe/dependencies. Return exact source, both build/test results, negative witnesses, scope, tool versions and applicable existing gates. Discard isolated patch if denied or failed. |
| 6. Integration decision, after 5 and adequate phase 2 evidence | Determine actual consumers, new build/verification path, baseline and optimized parity, Rust formatting/lint and detailed contract. Apply only after independent review and separate grant. | Preserve approved API or authorize a compatibility decision. Verify current and proposed paths in parallel on supported runner. Keep the old C source and build path available until review. Revert to previously verified source if needed. |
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
