# Data Lifecycle

- Trace sensitive fields through storage, logs, exports, error handling, and backups. Compare policy with the narrowest representations at each boundary.
- Check that cache keys, persisted records, and background work preserve ownership metadata. Review when retention or deletion reaches secondary stores and derived copies.
- Distinguish irreversible deletion from soft deletion, archiving, and deferred cleanup. Capture unknown provider retention guarantees as gaps.
- Cite file paths and field names rather than secret values or personal records. Use synthetic identifiers in the report.

## Trace Derived Copies

For deletion or retention work, list owned copies separately: primary record, index, cache, job payload, export, and backup. Use source and documented policy to determine which are immediate, asynchronous, retained under an exception, or not reviewed. A successful API response can mean a purge was scheduled rather than completed.

For data-writing changes, trace which fields a serializer, log, export, or downstream job actually receives. Do not assume an omission from the API shape removes the same field from logs or telemetry. Cite configuration keys and data categories without copying values into the report.
