# Regression Checks and Examples

## Establish Sensitivity

When practical, run the same test against old behavior and the fix in an isolated checkout or fixture. Use the same relevant setup. Verify that the old run reaches the intended assertion: a missing file, setup rejection, or unrelated timeout is not the expected regression failure. Do not revert the user's work to conduct this comparison.

When a prior run is impractical, inspect the old path and explain how it differs at the assertion. Label this as source reasoning, not an observed old-version failure. A failing assertion caused by an intentional temporary perturbation can demonstrate test sensitivity but does not reproduce the original bug.

## Example: Clearing an Optional Setting

The old path treats an empty value and an omitted field as equivalent. Seed a nonempty setting, send an explicit clear, then read it back through the public boundary. Add a neighboring request that omits the setting and verify it remains unchanged. A test that checks only the success status catches neither failure.

## Example: Late Completion Overwrites Newer State

Two responses arrive out of order. Use deferred completions to release the newer response first and the older one second, then assert the final visible state. Do not depend on real latency or only assert that both requests were sent.

## Example: Compatibility Fixture Drifts With the Implementation

If the test regenerates expected output with the same serializer under test, it can accept a breaking format change. Use a fixed prior-version fixture or assert the compatibility properties directly. Updating a fixture should come with a reason, not just a new snapshot.
