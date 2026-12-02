# Failure Isolation

Pick two comparable runs that differ in one relevant condition. Preserve results from the baseline; replacing the log with the final passing retry makes the failure harder to investigate.

| Pattern | Focused Comparison | Possible Correction After Confirmation |
| --- | --- | --- |
| Passes alone, fails in suite | Capture order and run suspected predecessor followed by the failing test | Restore shared state, test-local caches, or environment in teardown |
| Fails only with multiple workers | Run the same tests serially and concurrently; look for shared ports, directories, and records | Allocate unique resources or enforce the intended ownership boundary |
| Depends on timing or a future | Control order with an event/barrier and observe the condition directly | Await readiness or use a bounded condition check with diagnostics |
| Depends on seed or date | Re-run with the failure seed or clock/timezone, then vary only that input | Pin controllable sources of time/randomness or handle the real input edge |
| Fails only under CI | Compare runtime, locale, filesystem behavior, test selection, and resource limits | Fix a demonstrated portability assumption or report a missing dependency |
| Depends on a remote service | Distinguish service failure from product behavior; compare with the repository's local fixture or integration lane | Use the right test layer; keep required service-dependent checks explicit |

## Reproduce The Invariant, Not The Coin Flip

If a rare interleaving is suspected, aim to create it deterministically: arrange the specific state and coordinate events with the test framework. A sleep may widen an observation window while diagnosing, but it is not proof of synchronization or a permanent remedy. Timeouts should report the awaited condition and observed state.

For example, a test that fails after a cache-populating test should run the two in the known order and assert the expected isolation boundary. Confirm the old behavior leaks state, fix cleanup, then run that pair and the original affected suite. If failures stop but the original condition cannot be recreated, report the run counts as limited evidence rather than claiming the flake was eliminated.
