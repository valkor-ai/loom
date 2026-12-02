# Release Integrity

- Identify who can change release inputs and who can publish. Separate pull-request checks from trusted publishing jobs.
- Compare artifact build and publish steps to verify that the published bytes come from the reviewed revision. Check whether checksums, signatures, or attestations are verified by the consumer rather than simply produced.
- Review workflow token scopes, protected environments, approvals, dependency pinning, and installer integrity checks. Distinguish repository settings that were observed from settings assumed by the workflow.
- Do not run publishing jobs or inspect credential values. Record missing deployment facts as unresolved.

## Trace The Artifact Handoff

1. Identify the revision selected by the build and the workflow event that selected it.
2. Locate the bytes actually handed to publish: the artifact identity or path, the producing job or workflow, and any verification that binds it to that revision.
3. Identify who approves publication and who can modify the workflow or its inputs. A job dependency establishes ordering; it does not by itself establish artifact provenance.
4. Follow the published checksum, signature, or attestation to the installation path. When the consumer follows a different path or no check is visible, state what the source actually supports.

For a placeholder publish step, report the configured controls but mark publication behavior unverified. Tag, branch, and environment protection may be outside the file; don't fetch account settings outside the requested review boundary.
