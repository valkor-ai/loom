# Measurement Design

## Define A Comparable Workload

Name the operation, input sizes or traffic mix, concurrency, and correctness checks before running it. For a parser, preserve the input distribution and output; for a service, preserve the request mix and state. A faster run that skipped errors, dropped work, or served a different payload does not establish an improvement.

Choose an unchanged revision or configuration as baseline. Keep runtime, build mode, dependency versions, resource limits, dataset, and benchmark command fixed unless one is the variable under test. Record cold start and warmed behavior separately. Use reproducible fixtures without production payloads or credentials.

## Match The Metric To The Claim

| Claim | Record | Handle Separately |
| --- | --- | --- |
| Lower latency | Median and relevant tail percentiles, observation count, and errors | Timeout or failure rates and warm versus cold requests |
| Higher throughput | Completed successful operations per interval at a stated load | Latency, queue growth, errors, and saturation |
| Lower memory | Peak and steady state at equivalent work | GC behavior, post-work retention, and cache size |
| Faster startup or build | Time to readiness or build completion | Fresh cache versus incremental build |
| Smoother rendering | Frame time distribution at the same scene and viewport | Correctness of animation, input response, and asset quality |

Don't report a percentile from a handful of samples as stable. Report what the actual sample supports. When a single run is expensive, state that the measurement is indicative and retain the raw observations.

## Control Drift

Warm the benchmark when measuring steady state, alternate baseline and candidate runs when practical, and keep measurement overhead the same. Repeat on an idle or comparably loaded environment. Record resets, warmups, seeds, concurrency, and unusual runs. Do not discard an outlier without an observable reason. If spread overlaps the claimed effect, treat it as inconclusive and narrow the workload or collect more comparable samples.

Choose the acceptance threshold before comparing. An illustrative record: baseline median request time 121 ms, candidate 108 ms (10.7% lower), with p95 moving from 168 ms to 174 ms under the same workload. This supports a median improvement, not an across-the-board latency win. A p95 ceiling of 170 ms would still fail.
