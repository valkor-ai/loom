---
name: release-verification
description: Verify the exact package, installer, plugin, or binary users will receive. Use for release candidates, packaged install or upgrade regressions, and platform support claims. Ordinary source tests or deployment health checks alone do not require this skill.
---

# Release Verification

Verify what users receive, not what happens to work from a development checkout.

1. Identify the candidate version, source revision, distribution channel, and promised platform or runtime combinations. Inspect the project's release workflow for the actual build and install commands. Record the artifact digest and compare it to trusted release metadata if available; a computed digest alone identifies the artifact but does not authenticate it.
2. Install the candidate into a clean profile or environment. Check the reported version and run one real user-facing operation through the intended entry point. Make sure it runs from the installed artifact, with no fallback to the checkout or an older installation. Use [artifact and install checks](references/artifact-and-install.md) for platform coverage and runtime evidence.
3. For an upgrade claim, start with an actual supported previous release in a separate profile. Follow the documented upgrade path and repeat the same operation. Use [upgrade and recovery](references/upgrade-and-recovery.md) when configuration, user data, or uninstall behavior can change.
4. Record each claimed target as passed, failed, blocked, or not run using the [release record](templates/release-record.md). Do not use one target's result to clear another. A replacement artifact needs new evidence for the checks affected by its contents.

Use the existing Loom verification result contract when working inside a delivery. For a standalone check, return the release record or a concise equivalent. Verification does not authorize publishing, signing, uploading, or changing a user's active installation.
