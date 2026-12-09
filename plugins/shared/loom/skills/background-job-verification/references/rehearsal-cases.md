# Rehearsal Cases

## Acknowledgement Is Lost After Commit

Deliver one synthetic message and arrange for the first acknowledgement to fail after the write commits. Redeliver the same operation identifier. Verify terminal processing and read back exactly one intended effect. Counting handler calls can prove redelivery happened, but cannot prove the effect was deduplicated.

## An Older Worker Finishes After Takeover

Use explicit synchronization to pause worker A before its final write. Advance a controlled clock or expire its lease through the supported test seam, let worker B finish, then release A. Read the final state and confirm the stale attempt cannot replace it. Do not rely on an arbitrary sleep to trigger overlap.

## A Provider Accepts a Request but the Client Times Out

Configure the test provider to persist the operation and return a timeout to the caller. On retry, verify that the client reuses the accepted idempotency key or reconciles the earlier result. A test that throws before the provider sees the request checks a different failure window.

## Exhausted Retries

Force an unchanged permanent failure through the configured retry limit. Verify the final failure record or dead-letter destination and that the failed job did not silently report completion. Use a controlled clock when backoff affects the test; distinguish a unit assertion on backoff from an observed broker scheduling result.
