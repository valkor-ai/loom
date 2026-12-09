---
name: dependency-upgrade
description: Assess or verify a dependency bump, lockfile refresh, or automated dependency PR. Use when deciding whether an update is needed, what its resolved changes affect, or which checks justify taking it. Do not use for ordinary feature dependencies unless upgrade compatibility is at issue.
---

# Dependency Upgrade

Start by distinguishing a review request from a request to edit dependencies. Do not install, update, push, or merge merely because a bot opened a PR.

1. Identify the requested reason, the old and new resolved versions, and the affected consumers. Inspect the manifest and lockfile together, or the pinned build input for CI or container dependencies. Read [change assessment](references/change-assessment.md) for resolver, platform, and upstream evidence.
2. Match verification to actual use. A build-time dependency needs a check that runs the affected build step; a runtime dependency needs a check on the behavior that calls it. Use [verification examples](references/verification.md) to choose the smallest credible check and grade the result.
3. When an update is requested, use the repository's package manager and update command. Keep unrelated lockfile churn out; if resolution requires broader changes, explain why before treating them as incidental.
4. Return a recommendation with a reason, concrete evidence, and any unknowns. Use the [upgrade record](templates/upgrade-record.md) for nontrivial reviews. A green suite is evidence only for the paths it actually exercises.

Use existing repository approval rules for changes. In a Loom delivery, report through the current verification contract; do not add extra gates.
