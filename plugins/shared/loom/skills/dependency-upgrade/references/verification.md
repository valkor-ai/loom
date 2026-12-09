# Verification Examples

| Update | Minimum useful evidence | Common false positive |
| --- | --- | --- |
| Runtime library | Exercise the real public path using the newly resolved version | Unit tests mock every call into the library |
| Build tool or generator | Run the affected generation or release build and inspect the consumed output | Project tests pass against cached generated files |
| Native dependency | Verify install or load on the important supported OS, architecture, and runtime | Build succeeds only on the maintainer's machine |
| CI action or build image | Verify the affected workflow, including runner and permissions assumptions | Local application tests pass but CI never executes the changed step |
| Lockfile-only bump | Perform the repository's frozen install or equivalent and check the affected behavior | Manifest looks unchanged, so the bump is assumed harmless |

## Example: Transitive Parser Update

The direct dependency and manifest remain unchanged. The lockfile resolves a different parser version, and only the import worker uses it. Verify a frozen install and an import covering accepted and rejected input. A passing UI snapshot does not test this change.

## Example: Bot Update to an Artifact Builder

The repository's normal unit job does not run the publishing workflow. Exercise the build in its supported non-publishing mode and inspect the artifact that downstream users consume. If only the workflow syntax was inspected, do not call the artifact verified.

Record exact commands, resolved versions, and observed outcomes. If a platform or toolchain is unavailable, mark that lane unverified; do not treat environment setup failures as confirmed dependency regressions.
