# Review Decisions

## The line moved

A comment asks for cleanup on a failed export. The referenced function disappeared in a refactor. Trace the current error path through the replacement worker. If the temporary file still survives a failed write, the concern remains valid. A stale line anchor alone does not establish that a defect is fixed.

If the current code already handles the case, cite the current location and the relevant check. Do not create an empty change just to answer the comment.

## The concern is valid but the remedy is too broad

A reviewer suggests enabling a plugin on every install because fresh installs leave it inactive. Verify both a missing preference and an explicit opt-out. Initialize only the missing preference. Check that reinstalling with an explicit false value keeps it false.

Possible reply after both checks pass locally: "The installer now enables the plugin when no preference exists. I also checked that reinstall preserves an explicit opt-out. The fix is local and hasn't been pushed."

## Two requests conflict

One reviewer wants an omitted field to clear a setting; another expects partial updates to preserve it. Check the published update contract and real consumers. If omission already means preserve, test omission separately from explicit clearing. If there is no accepted contract, ask which behavior is intended before changing that field.

## The evidence is incomplete

A bot claims a platform-specific install path fails. A passing build on a different platform does not disprove it. Report the exact target you checked, what source inspection establishes, and the smallest missing platform check. Avoid reporting a potential problem as either confirmed or resolved.
