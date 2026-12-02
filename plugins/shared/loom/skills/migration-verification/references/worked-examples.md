# Worked Migration Examples

These examples are hypothetical. Adapt the cases to the repository and run the checks before recording results.

## Rename A Writable Field During A Rolling Upgrade

The old application writes `display_name`; the new application wants `preferred_name`. Both run for part of the rollout. Reinstalling the old binary is the stated recovery path.

| Stage | Rehearsal | Must Observe |
| --- | --- | --- |
| Expand | Add the new field and run reads and writes with the old binary | Existing behavior is unchanged |
| Coexist | Write through each version, then read through the other version | The latest committed value is visible under the agreed authority rule |
| Backfill | Interrupt before commit, after commit, and around the checkpoint; retry a completed batch | No skipped records or stale overwrite of a concurrent user edit |
| Recover | Reinstall the old binary after the new version commits an update | The original application reads the latest value without losing the new write |
| Retire | Check supported clients and jobs no longer use the old field | Cleanup no longer removes a required read, write, or recovery path |

If only the initial copy works, hold before switching authority. Deferring the field drop makes the old version startable, but does not make new writes readable by it.

## Retire A Legacy Event Field

The producer sends a new field while workers and retry queues may still contain old messages. Keep one serialized event from each version. Verify new workers process old events correctly, supported old workers tolerate new events, and replaying the same event does not duplicate its durable effect. Include a delayed event from before cutover; deploying the new producer does not empty a retry queue.

At cleanup, name the maximum supported message lifetime and any replay/backlog policy. If old events may be replayed indefinitely, decide how they remain readable before deleting compatibility. Record the required recovery or replay check as pending if there is no representative queue fixture.
