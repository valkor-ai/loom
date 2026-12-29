# Flag Evaluation Cases

Start with the application's evaluation boundary: what identity and attributes are available, which configuration version was used, and which branch actually ran. A mock returning true only proves the enabled implementation, not provider targeting, caching, or propagation.

| Case | Observable check |
| --- | --- |
| Flag disabled | Intended existing behavior remains and the new side effect does not occur |
| Enabled for selected identities | Intended account or user receives the new result; a comparable excluded identity does not |
| Missing identity or unknown flag | The caller gets the accepted default; the omission does not widen exposure |
| Provider unavailable or invalid value | The actual fallback or cached result matches the application's contract; record which was used |
| Flip after the app starts | Each relevant process or session receives the new setting within the supported propagation window |
| Old and new instances coexist | Both versions handle any state written while exposure changes |

## Worked Case: Account-Scoped Export

Use two accounts, one eligible and one excluded, and two users in the eligible account. Verify that both eligible users see the same export format on fresh sessions and the excluded account still receives the original format. Confirm that an already authenticated user changing accounts gets the right variant and does not inherit the previous account's cached decision. Do not reuse one browser identity for all lanes without clearing or switching the state that participates in targeting.

Check the SDK's actual failure semantics. [OpenFeature's flag evaluation specification](https://openfeature.dev/specification/sections/flag-evaluation/) is an example of a typed API with a caller-supplied default. A provider may serve cached or stale data before an evaluation becomes an error; record what the app observed instead of assuming the default ran.
