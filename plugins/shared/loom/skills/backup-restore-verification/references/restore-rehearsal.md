# Restore Rehearsal

## Verify The Target Before Starting

- Confirm target identity and write destination with the supported tool and a read-only check. A different directory, namespace, or account name is not sufficient if it still points to the source database, buckets, or queues.
- Keep email, webhooks, live workers, and other external effects disabled or isolated before starting recovered services. Do not bring production credentials into a disposable environment.
- Confirm the intended starting state. An empty target checks whether the backup stands on its own. A deliberately seeded target checks skip, merge, or overwrite behavior only when that mode is supported. Inventory pre-existing objects so a skipped restore cannot look like recovered data.
- Verify that all relevant backup components refer to a compatible logical point. For point-in-time recovery, verify the base snapshot and required log coverage through the requested point; do not equate the requested recovery timestamp with the achieved one.

## Keep Evidence For Each Boundary

Record which objects were restored, skipped, or failed. Then verify live reads of representative records, related entities, and blob contents. A resource definition can be restored successfully while its volume or external store is still empty. Include a required write or continued processing only when doing so is part of an authorized isolated drill.

For example, [Velero's restore reference](https://velero.io/docs/main/restore-reference/) distinguishes namespace mapping, existing resources, and volume data policy. Treat those as separate checks when using that tool. Use the project's supported restore commands rather than adopting a new backup product for verification.
