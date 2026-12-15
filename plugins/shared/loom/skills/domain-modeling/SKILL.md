---
name: domain-modeling
description: Clarify conflicting business terms, model lifecycle rules, or draft a project glossary and architecture decision record (ADR). Use when deciding what a concept means or which transitions are valid, not merely when reading existing terminology.
---

# Domain Modeling

## Ground the terms

Start with the project's glossary, accepted requirements, examples, and existing records. Compare the same term across callers and owners. Separate how the system behaves today from what stakeholders have agreed it should do.

## Challenge the model

Test a concrete scenario and its nearest counterexample. Use [lifecycle examples](references/lifecycle.md) for ownership, transitions, and ambiguous terms. Ask a targeted question only when evidence cannot resolve a choice that changes behavior. Keep unresolved proposals visibly provisional.

## Record only what is needed

Use the repository's existing documentation layout. For documentation work, use the [glossary entry](templates/glossary.md) for shared meaning or the [decision record](templates/decision.md) for an enduring choice with material alternatives. Do not automatically create either file during discussion or rewrite accepted decisions as if they had never existed.

When working inside Loom, preserve the current approved scope. A proposed definition is not permission to rename public fields, migrate stored data, or change the task contract.
