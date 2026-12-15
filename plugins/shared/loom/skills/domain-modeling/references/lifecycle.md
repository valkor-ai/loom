# Lifecycle and Ownership

## Example: cancellation requested versus cancelled

A customer requests cancellation after payment but before shipment. Support says the order is cancelled; fulfillment still has a pending dispatch. Determine whether the term describes a request, acceptance by fulfillment, or completion of a refund.

| Situation | Question that distinguishes the rule |
| --- | --- |
| Dispatch starts while cancellation is pending | Which owner decides whether dispatch may continue? |
| Fulfillment accepts but refund fails | Is cancellation complete while payment recovery remains open? |
| Customer retries the same request | Does this return the prior result or start another operation? |
| A late confirmation arrives after rejection | Which event is authoritative, and can state regress? |

Avoid forcing a single status onto independent lifecycles. When two contexts use the same word differently, qualify each meaning and describe the event or translation that connects them. Do not infer a business rule solely from a database column name.

For each accepted rule, give a concrete allowed and prohibited transition. Check whether existing tests and consumers reflect that rule. If not, identify the mismatch rather than silently changing the definition to fit the implementation.
