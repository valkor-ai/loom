# Evidence and Rollback

Pick the observation a reviewer would need to decide whether to accept the change. Keep it next to the claim. Skip headings and diagrams when a sentence suffices.

## What changed for a user?

For an installer fix, distinguish discovery from copying files. If verified, describe the observed transition: "A fresh profile now lists the plugin after installation. Reinstalling a disabled profile leaves it disabled." If you only checked package contents, say activation remains unverified.

For a performance change, compare the same operation, inputs, runtime, and success criteria. If the median improved but the tail missed its budget, show both. A lower median alone would hide a release blocker.

## Who needs to act if this is reverted?

For an asynchronous change, a short sequence can expose the decision:

    Old: acknowledge -> persist
    New: persist -> acknowledge

Explain the tradeoff: a crash between steps can now cause redelivery. Cite the duplicate-handling check or flag it as missing. Check whether older workers can consume messages already queued by the new version. Reverting a commit does not rewrite those messages.

For a migration, name the first irreversible operation and the affected consumers. Distinguish reverting application code from restoring data. Do not claim rollback was rehearsed unless the recovery path actually ran.
