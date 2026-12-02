# Consumer Compatibility

Inventory supported consumers using package references, documented integrations, and available usage records. Include queued events, scheduled jobs, scripts, and persisted configuration that survive deploys.

Test the combinations that the rollout can actually produce: old consumer with new producer, new consumer with old producer, and delayed old messages after cutover. Assert public behavior such as defaults, serialization, exit status, and retry semantics. For events, include replay and duplicate processing where applicable.

Record migration ownership, the replacement behavior, and the compatibility cutoff. Telemetry showing no old-version traffic is useful only for the observation window and surfaces measured. Identify offline or infrequent consumers separately.

## Build The Minimum Useful Version Matrix

Map compatibility in both directions before deciding to test both. A staged rollout may guarantee that the producer changes first but still allow older queued events to reach a new consumer after rollback. List the order guarantees and add only version pairs that can occur under rollout, rollback, or replay.

| Surface | Check The Caller Actually Observes |
| --- | --- |
| API response | An older client still accepts the new representation and can read the required fields and defaults |
| Request parsing | The new version accepts old requests during overlap, or rejects them with the documented result at the cutoff |
| Events and jobs | Delayed or repeated messages retain their meaning and do not perform a durable effect twice |
| CLI and configuration | Existing scripts keep working with the supported flags, output, exit code, and default config precedence |

Test behavioral parity, not just successful parsing. Keep at least one fixture produced by the old version rather than regenerating the entire test set with the new serializer. At retirement, separate a consumer confirmed migrated from one inferred inactive; gate deletion on the project policy and the evidence for those cases.
