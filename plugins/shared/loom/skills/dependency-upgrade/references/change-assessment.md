# Change Assessment

## Read the Resolved Change

- Separate a version-range edit from a lockfile-only update. Confirm which versions and instances the package manager resolves for each affected workspace or target.
- Identify whether each changed dependency participates in the shipped application, build or generation, tests, packaging, or CI. A development-only package can still change the released artifact.
- Inspect changes beyond versions: new dependencies, registry or source changes, install hooks, peer constraints, minimum runtime, and platform-specific bindings. Explain unexpectedly broad resolver churn rather than assuming it is formatting.

## Corroborate Upstream Claims

- Prefer release notes, source tags, documented compatibility policies, and registry metadata for the exact version range. A patch number is not proof of compatibility, and a new major is not proof that a particular consumer breaks.
- For a vulnerability-driven bump, match the advisory's affected range to the resolved old and new versions and record what is confirmed about the deployed surface. A scanner report or manifest edit alone does not establish that the shipped artifact is fixed.
- For CI actions and build images, check the pinned ref, runner or base-image requirements, permissions changes, and the actual workflow that uses the dependency. Do not infer compatibility from application tests.

## Decide What to Take

Favor a focused update when the upgrade has a clear reason and the affected behavior can be verified. Separate unrelated upgrades when their combined effects would make a failure hard to attribute. If taking the update also requires a schema, data, or external contract migration, state that as separate work with its own verification.
