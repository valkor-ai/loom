# Verification and Examples

| Check | What it can establish | What it cannot establish |
| --- | --- | --- |
| Source and link inspection | Referenced commands, files, dashboards, and owners exist or are documented | The procedure works in the stated environment |
| Reader walkthrough | The instructions contain enough information to choose the correct action without relying on author context | Tool execution or provider behavior |
| Supported dry run | The checks explicitly implemented by the dry-run mechanism | Writes, asynchronous completion, or recovery behavior |
| Disposable-environment rehearsal | The observed steps and postconditions in that environment | Production parity not represented by the rehearsal |

For a reader walkthrough, start at the example trigger. Locate the inputs, identify the target, and follow both the normal path and one realistic stop or recovery path. Resolve ambiguities in the document rather than adding verbal context.

## Example: Retry a Stalled Export

A retry command returns an accepted request, but that response does not prove that an export was regenerated. First inspect the original job's terminal state and documented idempotency behavior. After an authorized test retry, observe the terminal state for the new job and confirm that the expected artifact exists. If the first request timed out, locate it by correlation ID before issuing another one.

## Example: Roll Back a Worker

The old worker binary can start, but the new version changed the queue message shape. Verify the documented compatibility or drain procedure before switching workers. If the queue cannot be consumed by the old version, record forward repair as the supported path rather than describing binary rollback as safe.
