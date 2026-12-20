---
name: systematic-debugging
description: Isolate the cause of a reproducible defect, broken build, or unexpected runtime behavior before choosing a fix. Use when the failing mechanism is unclear. For intermittent test isolation, use flaky-test-diagnosis; for assessing incident impact, use incident-triage.
---

# Systematic Debugging

## Establish the failure

For a failing GitHub PR check, use [CI diagnosis](references/github-checks.md) to identify the exact job and revision before reproducing locally.

Capture the smallest input, environment, and command that expose the discrepancy. State the expected result and its source. If setup fails before the suspected path runs, resolve or report that blocker separately. Keep diagnosis-only requests read-only.

## Locate the divergence

Compare a working case with the failing one. Follow the same operation through its actual boundaries. Use [boundary tracing](references/boundary-tracing.md) when different layers appear to disagree, and [timing checks](references/timing.md) when completion order matters.

## Test a prediction

Choose the lowest-cost observation that distinguishes plausible explanations. State what would disprove the leading hypothesis. Change one condition at a time. If the result contradicts the prediction, revise the explanation rather than stacking speculative fixes.

## Close the loop

When repair is in scope, fix the owner of the violated invariant and rerun the original reproducer plus a nearby unaffected case. If the cause remains uncertain, report the last confirmed good boundary, first observed failure, and missing observation. Inside Loom, return findings through the current task contract; do not create another approval stage.
