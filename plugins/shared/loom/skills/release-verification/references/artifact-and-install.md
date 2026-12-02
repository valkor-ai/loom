# Artifact and Install Checks

- Run the documented install command for the distribution route under test. If you only have a locally built candidate, label the result as candidate verification; it does not cover download or installation from the public channel.
- Start from a disposable profile with no prior installation. Keep the checkout out of the working directory and verify executable paths, plugin registration, or loaded module paths as appropriate. Check declared prerequisites without silently borrowing tools from the developer environment.
- Check both discovery and execution. For a plugin, confirm the host lists it and perform a representative invocation with an observable result. A cache entry or copied files alone do not prove activation. For a CLI, run a small operation that exercises runtime dependencies; a version flag alone may not load them.
- Record the OS, CPU architecture, host version, and install route actually used. Emulation and cross-compilation can provide useful evidence, but do not substitute for a native run when the claim is native support. Mark unavailable combinations as not run and identify the missing environment.
- If the artifact fails and the checkout succeeds, compare the packaged entry points, permissions, and bundled files before changing application logic.
