# Bottleneck Diagnosis

Preserve a reproducible slow scenario and a representative normal case. Use a focused trace or profile to identify where elapsed time or memory is spent. A sampled stack is a clue, not proof that a frequently sampled operation drives end-to-end cost.

| Observation | Next Comparison | What Can Mislead |
| --- | --- | --- |
| CPU rises with input size | Sample the hot path at two representative sizes and check allocations | Profiles collected with debug builds or unrelated background tasks |
| CPU stays low while latency rises | Compare execution time with time waiting for I/O, locks, or queue slots | Reducing compute inside a path dominated by waiting |
| Requests slow under concurrency | Compare single-worker and intended concurrency; inspect pool saturation and queue depth | Raising concurrency while moving the wait downstream |
| Heap grows over repeated operations | Compare peak and retained memory after equivalent batches and cleanup | Treating warm caches or runtime-reserved heap as leaked objects |
| Interaction drops frames | Capture the same interaction and scene; separate main-thread, rendering, and asset loading cost | Changing scene complexity or quality while comparing FPS |

Test a hypothesis that predicts a measurable effect. Examples: consolidating repeated reads should reduce query count for the same result; removing duplicate conversion should reduce allocations on the same payload. Re-measure and verify the prediction before broadening the patch.

Keep native profiling separate from timing used for a claim if the tool materially changes execution. Prefer existing profilers, counters, or traces to permanent instrumentation. Remove temporary logs containing inputs or internal identifiers, and leave a short note about hardware or workload limits.
