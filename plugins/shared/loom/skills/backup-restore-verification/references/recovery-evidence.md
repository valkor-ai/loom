# Recovery Evidence

- **Recovery point objective (RPO):** the accepted loss window. Determine the latest consistent point actually recoverable, and compare it with the agreed incident or drill cutoff. A timestamp on a backup object is not enough. Use committed test markers or a trustworthy recovery watermark, and verify that expected earlier state is intact.
- **Recovery time objective (RTO):** the accepted service recovery window. Measure from the agreed start event to defined application usability. Report provisioning and restore time separately where useful. If the drill starts with a ready target, it cannot establish an end-to-end RTO that includes provisioning.

## Worked Case: Database And Attachment Store

The drill cutoff is 12:00. The restored database has committed markers through 11:55, but references an attachment created at 11:54 that is absent from the recovered object store. Do not report a five-minute loss: the 11:55 application state is inconsistent. Find the newest point for which both stores meet the invariant, or mark the recovery point unverified.

The restore job completed in eight minutes, but the application read and file download passed after eighteen. The eight-minute figure describes the job; the eighteen-minute figure is bounded by the drill's actual starting point and usability criteria. State any excluded detection, provisioning, traffic cutover, and other readiness steps before comparing it with the team's RTO.

For point-in-time recovery, include a committed marker before the intended point and one after it. The earlier marker should be present and the later one absent. One marker pair alone is not proof of complete data integrity; also check the application invariants most sensitive to partial recovery.
