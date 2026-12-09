---
name: background-job-verification
description: Verify delivery and recovery behavior for queue consumers, webhooks, scheduled jobs, or asynchronous workflows. Use when correctness depends on retries, duplicate delivery, partial completion, leases, or ordering. Not needed for local async code without a durable work boundary.
---

# Background Job Verification

Verify the business outcome independently of whether the job runner reports success.

1. Identify how work becomes durable, when it is acknowledged, and where business effects become durable. Read [failure boundaries](references/failure-boundaries.md) to select failure cases that are possible under the actual broker and handler contracts.
2. Choose the invariants that matter for the change: no lost accepted work, no duplicate effect, no stale update, or visible terminal failure. Use stable operation identifiers and assert the persisted outcome, not just logs or call counts.
3. Exercise the normal path and the relevant failure or replay path using synthetic inputs and isolated infrastructure. Read [rehearsal cases](references/rehearsal-cases.md) for deterministic ways to force a crash window or redelivery. A fake broker proves handler logic, not broker semantics.
4. Record the mechanism, environment, injected condition, observed final state, and remaining gap. Use Loom's existing verification result when inside a delivery.

Do not replay production events, purge queues, or change retry settings without separate authorization. Do not prescribe new infrastructure where the existing implementation can meet and prove the contract.
