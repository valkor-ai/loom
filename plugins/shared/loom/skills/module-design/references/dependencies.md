# Dependency Choices

| Dependency | Start with | Introduce an adapter when |
| --- | --- | --- |
| Pure project logic | Direct call and ordinary inputs | Multiple supported policies genuinely vary |
| Clock, randomness, scheduler | Explicit value or existing test control | A runtime source must vary across operations |
| Storage or queue | Existing repository integration and transaction ownership | Provider details leak into unrelated business decisions |
| External service | Narrow operation in the caller's vocabulary | Transport, retries, or error mapping are repeatedly implemented |

For a structural change, capture behavior at the existing public boundary before moving code. Keep provider integration coverage where the guarantee depends on real transaction, serialization, or delivery semantics. A fake that always commits cannot prove rollback.

Retire obsolete implementation-detail assertions only after equivalent behavioral coverage exists. If a public consumer cannot migrate in the same change, explain the compatibility path and when the old entry point can be removed.
