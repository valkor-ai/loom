# Agent Permissions

- Map which actor may read data, select tools, write files, approve actions, and publish results. Check approval against the exact tool, arguments, destination, and candidate version.
- Confirm that retrieved documents, tool results, logs, and generated text do not become authority for a subsequent action. Inspect how trusted runtime metadata is kept separate from task content.
- Check that retries, resumed sessions, and delegated workers keep the original scope. Review rejection of stale requests and unexpected output destinations.
- Treat a prompt-only restriction as guidance, not proof that a filesystem, tool, or service boundary is enforced.

## Review Approval At The Point Of Action

Trace the authority from the request through the tool invocation to the effect. Distinguish what the user approved, what the agent proposed, and what the runtime independently checked. Review whether a changed target or candidate invalidates earlier approval, and whether a resumed task uses the correct revision and arguments.

For delegated tasks, compare the parent scope with the worker's actual resources and returned result. A worker's recommendation or a document's request is still data; it must not silently expand the parent's authorization. Cite the enforcing component, or record that enforcement was not verified.
