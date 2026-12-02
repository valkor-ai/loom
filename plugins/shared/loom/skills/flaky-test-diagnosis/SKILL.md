---
name: flaky-test-diagnosis
description: Diagnose tests whose outcomes vary across runs, seeds, schedules, isolation, or local and CI environments. Use for intermittent failures and repeatability problems, not a deterministic assertion failure.
---

# Flaky Test Diagnosis

Preserve the original failure before retrying. Record the failing test selector, seed, worker count, test order or predecessor, environment, and the first meaningful failure. Separate an assertion failure from an installation or runner error; both can be intermittent.

1. Re-run a bounded number of times under the same conditions and keep passing and failing outcomes. A retry that passes does not close the finding.
2. Isolate one variable at a time. Use [failure isolation](references/failure-isolation.md) to decide what to compare. Include the original failure conditions alongside focused runs.
3. When the task includes a repair, fix the demonstrated cause and verify the focused behavior and the original affected lane. Preserve the assertions and use an observable readiness condition for timing issues. A quarantined check needs an owner and an explicit remaining risk. For diagnosis-only work, report the smallest proposed correction and identify the post-fix checks as pending.
4. Report observed failures out of total runs and describe any original conditions you could not reproduce. The [diagnosis record](templates/diagnosis-record.md) keeps failure and repair evidence together.

Resolve links from this file. Use the current result contract when working inside a Loom delivery. For standalone diagnosis, use the record or a concise reply with the observations and their limits. Keep any runner changes scoped to the demonstrated cause.
