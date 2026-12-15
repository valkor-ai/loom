# Trace One Operation

Start with the incorrect result and work back toward its inputs. At each handoff, compare the same operation ID, revision, and target. A correct producer log does not prove the consumer received or used the value.

| Symptom | Competing explanations | Discriminating observation |
| --- | --- | --- |
| Installed command behaves like an older build | Wrong binary selected or stale packaged code | Compare resolved executable path and reported build ID with the artifact |
| API returns an old setting | Write dropped, replica delayed, or cached read | Compare write result, authoritative readback, and client response for the same record |
| CI cannot load a module | Missing generated file or wrong working directory | Check the resolved import path and artifact manifest in the failing job |

## Worked example: plugin files exist but no skills appear

1. A copied manifest establishes only that files reached the cache. A registered service establishes a separate connection, not skill discovery.
2. Compare the host's active profile with the installation target. Inspect discovery results and the effective enablement preference.
3. In an isolated profile, vary only activation. If the same package becomes discoverable, focus on registration or preference handling. If it does not, inspect manifest compatibility and lookup paths before changing the installer.
4. Check fresh install and explicit opt-out separately. A fix that unconditionally enables the plugin would solve one case by breaking the other.

Prefer existing diagnostics. If temporary instrumentation is authorized, log only the minimum safe fields, remove it after diagnosis, and rerun the reproducer without it.
