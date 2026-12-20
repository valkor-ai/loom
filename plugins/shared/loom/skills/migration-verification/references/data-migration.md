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

## Reconcile By Identity

For a one-to-one backfill, pin an expected fixture from the old data independently of the migration code. Compare at the same logical snapshot. A global count and total can both pass when two accounts exchange balances.

```sql
-- Fixture tables have non-null account IDs; balances may be null.
SELECT account_id, balance FROM expected_balances
EXCEPT
SELECT account_id, balance FROM migrated_balances;

SELECT account_id, balance FROM migrated_balances
EXCEPT
SELECT account_id, balance FROM expected_balances;

SELECT account_id FROM migrated_balances
GROUP BY account_id HAVING COUNT(*) > 1;
```

For this fixture, all three results should be empty. The first two queries find missing, changed, and unexpected pairs; set comparison alone hides identical duplicates. Use the engine's equivalent when EXCEPT is unavailable. For a split or merge, define the new key and expected multiplicity first rather than applying a one-to-one check. Report mismatch counts, not sensitive row contents.

## Check The Upgrade Path, Not Just The New Schema

Run the old release against the expanded schema and upgrade from each supported starting shape. If a migration is skipped, repeated, or only partly applied, identify whether the tool can safely continue or requires operator repair. Check migration lock time and resource use against the actual engine and relevant table size; an in-memory stand-in does not prove production lock behavior.
