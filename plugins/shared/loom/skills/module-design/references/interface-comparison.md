# Interface Comparison

Sketch alternatives from the caller's perspective before committing to implementation. Consider a narrow local change and a different ownership model. Do not invent competing designs if the existing boundary already fits.

## Example: exporting a report

Today each caller chooses a destination, opens a temporary file, writes the report, handles cleanup, and renames the file. A failure in one caller leaves partial output behind.

| Option | Caller still controls | Module guarantees | Cost |
| --- | --- | --- | --- |
| Keep existing calls | All sequencing and cleanup | Individual operations | Repair and test every caller |
| Shared atomic writer | Destination and content generation | Publish only on success, clean up on failure | Define filesystem assumptions and failure behavior |
| Full export service | Report request | Rendering, destination selection, publication | Couples callers to one policy and may hide needed choices |

If destinations vary but publication semantics are shared, the atomic writer is the smaller useful boundary. If some consumers stream directly to a network socket, do not force them through a filesystem interface.

## Decision checks

- Can a caller trigger a forbidden intermediate state? Who can prevent it?
- Does the proposed change remove coordination from real callers or move it into configuration?
- Which existing error, cancellation, ordering, or retry semantics would change?
- Is the new interface easier to verify through public effects than the old one?
