---
name: incident-triage
description: Classify runtime error reports, alerts, or issue clusters using supplied logs, telemetry, release history, and repository evidence. Use to assess impact, identify likely ownership, or prepare a triage handoff. Do not use for routine code review, an already isolated test failure, or automatic production changes.
---

# Incident Triage

Make the next decision clear: investigate the application, route to another owner, watch a known transient, or collect evidence before deciding. Triage does not mean declaring the root cause fixed.

1. Establish the scope: service, environment, UTC time window, affected operation, and comparison window. Separate affected users or jobs from event count. If only a screenshot or one stack trace is available, report the evidence limit rather than inventing reach or severity.
2. Group by observable failure signature and affected version. Spot-check samples before combining groups: identical errors can arise at different boundaries, and one incident can emit several errors from retries.
3. Follow the failing operation to the first boundary that differs from expected behavior. Read [classification and evidence](references/classification.md) for ownership clues and misleading signals. Treat release timing, stack ownership, and counts as clues, not conclusions.
4. Report confirmed facts, competing hypotheses, and the next check that would change the decision. Use the [triage record](templates/triage-record.md) for handoffs or multiple groups; see [worked examples](references/examples.md) for ambiguous cases.

Default to read-only analysis of supplied or authorized sources. Do not close or archive issues, page teams, roll back releases, or modify production from a triage request alone. Redact identifiers and payloads; report the minimum detail needed to correlate evidence.
