# Classification and Evidence

## Start With the Failed Operation

Use the user's attempted action or job outcome as the unit of impact. A retry that succeeds can still increase latency; a retry storm can inflate error counts without the same increase in affected operations. Compare error rate against the relevant traffic denominator if available. Say explicitly when only raw event counts exist.

Record versions and rollout percentages before comparing cohorts. A spike after rollout may reflect traffic shifting to that version. Compare equivalent regions, feature flags, browsers, or workload types before claiming a version regression.

## Classify at the Boundary

| Candidate | Useful evidence | What does not establish it |
| --- | --- | --- |
| Application regression | Failures concentrate in the changed path; an equivalent prior version or disabled flag behaves differently | An error first appeared after deployment |
| Dependency or upstream failure | Correlated request or job shows the upstream response, timeout, or unavailable dependency | An SDK appears at the top of the stack |
| Configuration or environment mismatch | Failures track an observable config, runtime, region, or network difference | A report comes from only one customer or environment |
| Expected or recovered failure | The public contract describes the condition and retry or fallback restores the intended result | A familiar exception title or a low event count |
| Unknown | Critical inputs or correlations are missing; competing explanations remain plausible | A dashboard labels the issue as noise |

External ownership and application responsibility can coexist. An upstream outage may expose missing fallback, bad retry behavior, or unclear user feedback in the application. State which owner can act on each observed failure.

## Choose the Next Check

- Compare matching successful and failed operations; use correlation IDs where available. Avoid collecting raw customer payloads.
- Inspect whether retry, fallback, or idempotency preserved the outcome before down-ranking severity. Do not reproduce side-effectful operations against production.
- If a group looks transient, record what would reopen it: recurrence, rising affected rate, or an unrecovered operation. Do not use arbitrary quiet-time thresholds as proof of resolution.
- Prefer one discriminating check over a list of generic diagnostics. Name what result would support or rule out each plausible explanation.
