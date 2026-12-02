# Access Control

- Follow identity from the authenticated request or job context to the server-side policy decision. Confirm that callers cannot select their own role or tenant by setting ordinary business fields.
- Compare authorization across read, write, export, background job, and bulk paths for the same resource. Check that the resource lookup and policy use the same tenant and ownership attributes.
- Review session expiry, revocation, and role changes against caches and long-lived jobs. Record where consistency depends on configuration or an external identity provider.
- Check whether side effects occur before authorization, and whether denied requests leave durable state or publish events. Use existing tests as evidence only if the outcome is observable at the relevant boundary.

## Compare The Same Resource Across Paths

Build a compact policy map from the repository: operation, caller role, owning tenant, enforcing component, and affected state. Include direct reads, exports, and background work where they share the same resource. A single generic permission check does not establish that the resource lookup is scoped to the authorized owner.

When a worker performs a previously authorized request, document whose authority the worker uses and which attributes remain valid when the job runs. Read existing fixture assertions for role changes, cancellation, or failed authorization. An assertion about the response alone does not establish that no state change or queued side effect occurred. Keep unsupported policy assumptions as gaps rather than inventing users, credentials, or live checks.
