# Migration Verification Matrix

- Revision and migration scope:
- Supported source versions and target version:
- Representative fixture and provider:
- Invariants that survive the migration:
- Authoritative data/contract during overlap:
- Last point where rollback is safe, and who owns recovery:

| Stage | Producer / consumer versions | Schema or contract shape | Check and expected outcome | Observed evidence or gap |
| --- | --- | --- | --- | --- |
| Before rollout | | | | |
| During version overlap | | | | |
| Interrupted and resumed migration | | | | |
| Recovery after new writes | | | | |
| Retirement of old path | | | | |

Record the proceed and stop conditions and the recovery path for each applicable stage. Mark excluded rows with a reason. Include the actual command, result, and evidence reference where a check ran. Label proposed checks and blockers separately; passing the migration command alone is not evidence of read or write compatibility.
