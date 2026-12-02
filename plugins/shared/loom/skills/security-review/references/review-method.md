# Review Method

## Scope And Coverage

For named files, keep discovery within that file set. If a file points to a build script, provider policy, or other dependency outside scope, record the unanswered question and the specific evidence needed. Resolve linked skill companions relative to the skill directory to avoid scanning the installation repository. Record the revision when available and treat missing metadata as a limitation.

For a diff, trace changed entry points to their authorization decision and durable effects. Include unchanged callers or adapters only where they establish the effective control. For a repository review, identify which applications, workers, clients, and deployable packages are actually shipped.

For each boundary, record the principal, protected resource, allowed operation, enforcing component, and source reference. Capture assumptions about identity providers, network placement, and configuration rather than treating them as observed facts.

Track each boundary as reviewed, blocked, excluded, or pending. A folder name or search result is not proof of review. Note why a boundary does not apply and do not count an exclusion as covered. When evidence is missing, name the specific policy, deployment setting, or owner decision needed to resolve it.

In a diff review, compare the authority and the effect before and after the change. A policy method can be unchanged while its caller now passes a different resource identifier. Look at the call sites needed to explain that change without assuming that every nearby service is in scope.

## Evidence And Review

A confirmed source finding names the principal, resource, expected control, reachable code path, and concrete effect supported by the source. Do not infer execution, compromise, or production exposure. If reachability or configuration is unknown, mark it needs validation.

Re-read the call chain for a guard that disproves the finding. For high-impact findings, seek independent source review when available; otherwise say that it was not independently reviewed. Consolidate findings with the same root cause and fix.

Rank findings by supported consequence and prerequisites. Recommend the narrowest enforcing boundary and a benign regression assertion, such as a denied fixture operation leaving state unchanged. Do not include exploit instructions. A defensive suggestion without an established defect is a hardening note.

## Separate Facts From Gaps

| Observation | Appropriate Conclusion |
| --- | --- |
| The source and policy define a control, and the reviewed code contradicts it | Cite the source path, the expected control, and the effect the source supports |
| A release job uses a tag prefix, but the tag-owner policy was not supplied | The tag filter is present; who can satisfy it is unverified |
| A third-party action uses a version tag, and no immutability policy was supplied | Record the configured reference and a pinning recommendation without claiming compromise |
| No issues were found in one file | Say which boundaries were reviewed and what could not be verified |

Summarize unavailable evidence in the handoff, with the exact document or owner who can resolve the gap. Do not treat the absence of a checked-in setting as proof of how a hosted service is configured.
