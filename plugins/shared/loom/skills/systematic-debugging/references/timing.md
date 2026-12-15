# Timing and Completion

Identify the event that actually completes the operation. A request returning, a task being queued, and durable data becoming visible are different events.

- Subscribe before triggering when an event can fire immediately. Match the intended operation rather than any event of the same type.
- Prefer a completion handle, controlled scheduler, or test barrier. For an eventually consistent read, poll a read-only predicate with a bounded deadline and report the last observed state. Do not poll by resubmitting the operation.
- Distinguish terminal failure from pending work. Abort on a known failure instead of reporting it as a timeout.
- When two completions can race, force both orders. Use separate operation IDs so an old result cannot accidentally satisfy the check.

Example: a file appears before its writer finishes. Waiting for existence cannot establish complete content. Observe the documented completion signal or atomic rename, then parse and check the final contents. Increasing a sleep only changes the odds of observing the partial file.
