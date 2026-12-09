# Boundary and Fixture Selection

| Failure mechanism | Likely test boundary | Keep real |
| --- | --- | --- |
| Pure transformation or validation | Unit | The public input and output of the transformation |
| Serialization or compatibility | Contract or integration | The production serializer, schema, and representative wire or persisted data |
| Persistence transaction or ordering | Integration | The relevant transaction and storage semantics |
| Multiple UI actions with shared state | Component or browser | The affected action sequence and rendered result |
| Build or installer packaging | Package or install check | The artifact generation or installation route |

Choose based on the defect, not the table alone. A unit test can catch pure ordering logic; it cannot prove that the database enforces the ordering under concurrent writes.

## Fixture Rules

- Include the smallest realistic state that distinguishes the failure. Add a neighboring unchanged case only where it guards against an easy overcorrection.
- Mock external conditions to make the case deterministic, not the code path you need to prove. For provider-specific semantics, use the repository's supported integration environment or state the gap.
- Use controlled time, deterministic inputs, or explicit synchronization where needed. Do not replace races with arbitrary sleeps or retries.
- Use synthetic, scrubbed data. Do not copy credentials, customer payloads, or production identifiers into the test.
