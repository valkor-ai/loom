# Procedure Design

## Before the First Action

- State the trigger and the observable conditions that make this procedure applicable. Include a nearby failure mode for which it is the wrong procedure.
- Show a read-only preflight that identifies the target and current state. Specify how to confirm the environment, version, owning service, and required permissions; a command prompt name alone is not proof.
- Use named parameters for environment-specific values. For each, say where the operator obtains it and how to verify it. Do not use real account data as sample inputs.

## During Execution

- Break at decision boundaries rather than putting every command in a pasteable block. Use a check, expected result, and stop condition where the next step depends on that result.
- Distinguish request acceptance from completion. For async work, state where to observe progress, what terminal states mean, and how long the system normally takes if a documented bound exists.
- Document what has already changed if a step fails halfway. Do not tell the operator to rerun a non-idempotent operation without checking whether the first attempt took effect.

## Recovery and Escalation

- Describe the last point at which reversal is still supported. If restoring an older binary does not reverse a state change, link to the correct restore or forward-repair procedure.
- Name the owner or verified escalation channel and what evidence to provide. Redact credentials and sensitive values; retain correlation IDs or artifact versions when permitted.
- Close with independent success checks and cleanup responsibilities. A command returning zero is not enough when the outcome is externally visible.
