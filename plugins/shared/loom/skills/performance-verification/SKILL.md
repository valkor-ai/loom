---
name: performance-verification
description: Plan or verify a measured performance change or investigate a reproducible performance regression. Use for latency, throughput, rendering, CPU, memory, or startup budgets when the result depends on a before-and-after comparison.
---

# Performance Verification

Start with the user-visible operation, its success criteria, and the affected environment. If the user asks whether a change is faster, make the comparison before optimizing. If they ask why an operation is slow, measure the slow case and capture a profile before selecting a fix.

1. Choose the workload and baseline. Use the project's existing benchmark or a bounded local workload. Record revision, inputs, build mode, resource limits, and what counts as completed work. Read [measurement design](references/measurement-design.md) for comparative claims.
2. Localize the cost. Read [bottleneck diagnosis](references/bottleneck-diagnosis.md) when the cause is uncertain. Change one plausible cause at a time; measure unprofiled runs separately from diagnostic traces.
3. Re-run equivalent work after the change. Compare distributions, error rates, and output invariants, not just time. Use the [benchmark record](templates/benchmark-record.md) for nontrivial results.
4. Compare measurements only across compatible conditions. When noise, a missing baseline, or a different environment prevents a conclusion, say so. Inside a Loom delivery, use the current result contract for commands, observations, and limitations. For a standalone review, report the same information using the benchmark record or a concise reply that fits the request.

Resolve links from this file. This is a targeted verification aid, not a mandatory load test or permission to use production systems, chargeable services, or private datasets.
