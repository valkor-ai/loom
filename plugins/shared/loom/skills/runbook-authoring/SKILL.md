---
name: runbook-authoring
description: Write or verify an operational runbook for a repository-owned service, job, release, or recovery procedure. Use when someone else must execute the procedure from written instructions. Do not use for routine README edits, active incident triage, or authorization to execute production actions.
---

# Runbook Authoring

Write for an operator who knows the system's basics but did not implement the change.

1. Identify the trigger, intended operator, target environment, and outcome. Inspect existing scripts, deploy configuration, dashboards, and team documentation before writing commands. Keep an existing runbook format when it already serves this purpose.
2. Separate checks from actions that change state. For each action, name the expected observation and what to do when it differs. Read [procedure design](references/procedure-design.md) when handling partial completion, retries, or recovery.
3. Test the document as a reader, using only its stated prerequisites and links. Prefer a disposable environment or supported dry run; use [verification and examples](references/verification.md) to report what that actually proves.
4. Use the [runbook template](templates/runbook.md) where the repository has none. Link to existing instructions instead of duplicating them. Mark unknown commands or thresholds as gaps rather than making them up.

Writing or reviewing a runbook does not authorize executing it against production. Use existing approval and verification requirements. Do not include live credentials or private payloads.
