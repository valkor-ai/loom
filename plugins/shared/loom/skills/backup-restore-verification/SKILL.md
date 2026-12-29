---
name: backup-restore-verification
description: Plan or verify a backup restore rehearsal, disaster recovery drill, or point-in-time recovery. Use when the question is whether backup data restores to a usable state within the accepted loss and downtime limits, not for ordinary installer or migration rollback.
---

# Backup Restore Verification

A successful backup is not proof of a successful restore. Establish a recoverable data point and show that the restored application can use it.

1. Identify what must be recovered, what can be rebuilt, and the applicable recovery point and time objectives. Inventory dependencies such as compatible application and database versions, linked stores, and required access without recording secrets.
2. Verify the restore target is disposable and distinct from the source. Use [restore rehearsal](references/restore-rehearsal.md) to choose a fresh or deliberately pre-seeded target and control external side effects. Use synthetic snapshots or authorized recovery data only.
3. Verify data and application behavior after recovery. Use [recovery evidence](references/recovery-evidence.md) to distinguish a completed restore job from restored service and to measure the confirmed recovery point and elapsed time.
4. Record the exercised scope, targets, observations, and gaps using the [drill record](templates/drill-record.md) when the result will be handed off. Attach evidence to the existing task when using Loom.

A planning request does not authorize restoring data. Never restore into production, overwrite existing data, redirect traffic, or delete backups without separate authorization for those actions. If isolation, access, or required data cannot be established, document what remains unverified.
