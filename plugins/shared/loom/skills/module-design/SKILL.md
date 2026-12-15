---
name: module-design
description: Compare module interfaces, simplify dependencies, or plan a focused structural refactor when callers must coordinate internal details. Use for design decisions and testability, not for diagramming existing architecture or routine readability cleanup.
---

# Module Design

## Find the decision

Trace one real caller through the behavior under discussion. Identify which rules the caller must know, where those rules change together, and who owns failures. A large file alone is not evidence that a split will help.

## Compare boundaries

Use [interface comparison](references/interface-comparison.md) when choosing between designs. Keep the current code as a baseline. Favor a boundary that hides a volatile decision while keeping caller-owned policy explicit. Reject an extra layer that only renames existing calls.

## Prove the proposal

Walk a normal case and a failure through the proposed interface. Identify affected consumers, observable compatibility, and tests that protect the boundary. Read [dependency choices](references/dependencies.md) when storage, frameworks, or external services affect the split.

Return a recommendation with a concrete caller example, tradeoff, and migration cost. For design-only requests, stop before editing. When implementation is requested, preserve public behavior unless the contract explicitly changes.
