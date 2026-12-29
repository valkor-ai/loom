# Rollout and Stop Evidence

| Record before expanding | What to compare |
| --- | --- |
| Exposure unit and variant | Users, accounts, or jobs that actually experienced the feature, not only configured allocation |
| Success and guardrails | Equivalent operations, time window, denominator, and failure or latency thresholds |
| Minimum usable evidence | Enough comparable observations for the decision; low traffic or missing telemetry means hold or unverified |
| Stop procedure | Who can stop exposure, how propagation is observed, and what happens to work already in progress |

Match region, version, and operation mix where they can explain the difference. A flat global error rate can hide high errors in a small treatment cohort. Define the project-approved thresholds and waiting period rather than inventing universal values.

## Worked Case: Turning Off An Async Feature

A new import flow queues jobs before the flag is turned off. Verify separately that new requests use the old flow, earlier queued jobs finish or enter the documented recovery path, and existing records remain readable. The dashboard showing off is not proof that workers stopped using cached config. Turning off new exposure is also not a rollback of completed writes.

For each hold, expand, or stop recommendation, record the revision and configuration, the observed cohort and time window, the evidence and gaps, and the next decision. Report the result of any authorized rehearsal separately from a proposed production action.
