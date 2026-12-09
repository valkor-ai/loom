# Worked Examples

## Third-Party Stack, Application-Owned Failure

The top frame is in a date library. Only the newly enabled import path fails, and valid old-format exports still import on the previous release. Route first to the import owner. Compare the normalized input passed into the library in both paths. The frame identifies where execution stopped, not who owns the failing input.

## High Event Count, Unknown User Impact

An alert reports 800 errors during a retry burst. Twenty job IDs are represented; completion records are unavailable. Report 800 events across 20 observed jobs, not 800 failed jobs or 20 definitively failed jobs. The next check is the terminal status for those IDs and whether retries caused duplicate writes.

## Apparent Rollout Regression With Unequal Exposure

Most failures happen on the candidate release, but it also serves most traffic in the only affected region. Compare failure rates for equivalent operations in that region by release and inspect regional dependency health. Until then, record both the candidate and the region as hypotheses rather than declaring a rollback necessary.
