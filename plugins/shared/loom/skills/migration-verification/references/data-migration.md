# Data Migration

Identify the currently supported schema, each writer and reader, and the invariant the migration must preserve. Use representative existing rows, including nulls, duplicates, and boundary values where relevant. A clean database install cannot establish upgrade behavior.

When versions coexist, verify the additive schema with the old application before enabling new writes. Rehearse an interrupted backfill, resume from its last durable checkpoint, and repeat a completed batch to check idempotency. Cover concurrent updates so a stale backfill cannot overwrite a newer value.

Compare durable readback, rejected rows, and domain invariants before applying stricter constraints. Define reconciliation for any intentional difference. For large tables, use the actual database engine to check locks, transaction duration, and batch behavior.

Retire old fields after the approved compatibility window and after evidence shows no supported reader, writer, or recovery path depends on them.

## Prove Progress And Reconciliation

- Specify which representation is authoritative during the overlap and how each reader handles records that have not yet been migrated. If both versions write, define how conflicts are resolved; a one-time copy does not keep two writable shapes in sync.
- Prove that the checkpoint never claims progress beyond committed data. In a disposable test, interrupt before and after commit and before recording progress. If data and progress cannot commit together, use a replay-safe batch and reconcile progress against durable data.
- If rows can change during the backfill, compare a stale candidate update with a more recent write. Assert that the migration preserves the newer value and that a retry gives the same result. Counting rows alone would miss this failure.
- Compare more than total counts: use representative field-level readback and domain invariants. Report rejected, skipped, and transformed records separately. Agree on how to handle anomalous data before making constraints stricter.

## Check The Upgrade Path, Not Just The New Schema

Run the old release against the expanded schema and upgrade from each supported starting shape. If a migration is skipped, repeated, or only partly applied, identify whether the tool can safely continue or requires operator repair. Check migration lock time and resource use against the actual engine and relevant table size; an in-memory stand-in does not prove production lock behavior.
