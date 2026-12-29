---
name: feature-rollout-verification
description: Design or verify a feature flag, cohort rollout, canary, or kill switch. Use when the expected behavior depends on targeting, configuration propagation, fallback, or stopping exposure. Do not use for routine deploy checks without staged exposure.
---

# Feature Rollout Verification

Verify the behavior each affected user or job receives, not just the configuration shown in a dashboard.

1. Identify the evaluation owner, targeting key, affected surfaces, rollout stages, and supported application versions. Agree on the intended default and failure behavior. A flag that controls exposure does not replace authorization.
2. Exercise the off and on paths, an eligible and ineligible identity, and the relevant error or stale-config path. Use [flag evaluation cases](references/evaluation.md) to verify the actual served result. Include old instances only when they can coexist with the change.
3. Before expanding exposure, define comparable cohorts, the observation window, and what would cause a hold or stop. Use [rollout and stop evidence](references/rollout.md) when judging whether the rollout can proceed or be stopped.
4. Report verified behavior, environment, and unresolved conditions. During a Loom delivery, attach the evidence to the existing task and Review process.

Use fixtures, test accounts, or an isolated environment. Reading a proposed rollout is not permission to change flags, targeting, or production traffic. Do not change exposure to collect evidence without authorization.
