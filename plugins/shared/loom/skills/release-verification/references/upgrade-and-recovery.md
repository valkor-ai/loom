# Upgrade and Recovery

Use two disposable profiles if a setting affects activation: one with the default setup and one with the setting explicitly changed by the user. Seed benign data and record which configuration and files the installer owns before running the documented upgrade.

- Confirm the expected version is active after upgrade. Check both a representative operation and preservation of settings, user data, or intentionally disabled features. A fresh install enabling a plugin is not evidence that reinstall should re-enable it.
- If uninstall is part of the release claim, verify that package-owned files and configuration entries are removed without removing neighboring entries or user-owned data.
- If rollback is supported, test it with the documented procedure on a disposable copy. Check that the older version can read the post-upgrade state. When a migration is irreversible, record the documented restore or forward-repair path instead of assuming reinstalling the older package reverses it.
