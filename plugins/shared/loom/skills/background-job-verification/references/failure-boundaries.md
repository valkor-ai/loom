# Failure Boundaries

| Failure window | Check what happens |
| --- | --- |
| Business state changes, but publishing fails | Can the system recover the intended work, or expose that it was never queued? |
| Worker dies before persisting an effect | Is the job retried or made visible as failed? |
| Effect persists, but acknowledgement fails | Does redelivery preserve a single business effect? |
| Lease expires while the original worker is active | Can an old worker still overwrite the new result? |
| External provider times out after accepting a request | Can the caller reconcile the outcome before creating another effect? |
| Retry budget is exhausted | Is failure visible, with enough context to route or recover it? |

Match the job's delivery contract. At-least-once transport can deliver duplicates even when normal runs are fast; it does not imply exactly-once effects. Check the scope and lifetime of the operation key against the retry and replay windows. If two distinct operations can share a key, suppressing a duplicate may instead drop legitimate work.

Keep retryability separate from correctness: permanent input failures should not retry indefinitely, and a retry that preserves local state can still duplicate an external effect. When verifying ordering, state what entity or partition the ordering applies to. Global ordering is rarely implied by a per-key guarantee.
