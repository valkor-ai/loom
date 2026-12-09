---
name: regression-test-design
description: Design or strengthen a focused regression test for a known software defect or changed behavioral invariant. Use when a proposed test must distinguish incorrect and expected behavior. For intermittent failures that are not yet isolated, diagnose them before designing the regression.
---

# Regression Test Design

Write a check that would catch the specific failure, not a check that merely runs the changed code.

1. State the invariant as an input, condition, and observable outcome. For a bug, describe what the old behavior did wrong. Separate user-facing behavior from the implementation details that can change again.
2. Choose the cheapest test boundary that still includes the mechanism that failed. Reuse the repository's harness and fixtures; read [boundary and fixture selection](references/boundaries.md) when deciding what to keep real.
3. Derive expected results independently of the code under test. Make setup failures distinguishable from assertion failures. Use [regression checks and examples](references/regression-checks.md) to establish sensitivity without disturbing the current working tree.
4. Run the focused test and any adjacent checks needed for affected shared behavior. Report the specific invariant, observed results, and whether old behavior was actually exercised. In Loom, use the existing verification contract; do not require an extra report or stage for every fix.

If the request is review-only, propose the test and its expected failure without editing. Do not rewrite production behavior to satisfy a test that contradicts the accepted requirement.
