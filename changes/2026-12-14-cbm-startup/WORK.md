# Startup work ledger

## Current position

Installed and enabled. Live handoff awaits normal client exit. The user requested implementation and updated
documentation after the isolated permanent-daemon evaluation.

## Next action

W-004. Workstation owner to verify permanent status and registration after normal disconnect. Do not interrupt clients.

## Tasks and findings

Initial assignments follow. Use the latest dated or numbered disposition for each item. W-004 remains in progress.

- W-001 In progress (AC-1). Check whether native daemon start promotes an
  existing temporary daemon without interrupting its client. Use a disposable
  process and compare PID and RPC health. Block disruptive transitions.
- W-002 Open (AC-1). Use an isolated registered Git root to verify startup
  from cache and changes while offline. Require Git scan, matching hashes,
  no redundant refresh and failure on invalid paths.
- W-003 Open (AC-2). Align lifecycle, toolstack and workspace instructions.
  Check links, unit syntax, tests and both existing documentation edits.
- W-004 Open (AC-3). Check user destinations before installation and verify
  installed bytes, enablement, active mode and each live project's state.

W-001 Resolved. In isolation, daemon start returned success but left the
session-managed PID and RPC intact. Do not stop live clients. Retry on a
systemd schedule while this mode owns the endpoint, then verify permanent
mode explicitly. Separate registration failure from daemon lifetime.

W-002 In progress. Validate roots against the configured workspace, check
native JSON status and compare stored source hashes after the first scan.

W-002 native result. Two temporary repositories registered and reported Git
scans after startup. The edited fixture's new symbol was present and the
unchanged generation stayed at 16:18:55 UTC. Neither needed a forced refresh.
The private daemon stopped and the fixture was removed. Test the same path
through the user manager, including deferred handoff from a temporary daemon.

W-003 In progress. Eleven unit tests passed including refusal, pagination,
client protection and the single refresh limit.

W-002 Resolved. Temporary systemd units used private paths, unique names
and an eight-second retry interval. Exit 75 preserved the test client.
After disconnect the retry started permanent mode and the second unit
verified both Git watches. The journal recorded two successes and zero
explicit refreshes. The new symbol was present and the untouched index
kept its generation. A completed oneshot may lose its start timestamp,
so the guide uses the journal as the registration receipt.

W-005 In progress (AC-2). Clean interactive and login Bash checks selected
Headroom CBM 0.11.0 and RTK 1.2.0. The managed PATH blocks run last.
Correct the inventory and both lifecycle tables. Use explicit standalone
paths. Shell edits are outside the requested implementation.

W-005 Resolved. Documented observed PATH order and explicit launcher paths.
W-003 Resolved. Updated the workspace, lifecycle, inventory and recovery
steps. Checked relative links, service syntax and repository hooks. vexp
verification was unavailable from the parent workspace.
W-004 In progress. The user manager reported both names absent and the
helper path was unused. Install the verified files with exclusive creation.

W-004 observation. Initial files installed and enabled. The live daemon
remained session-managed with its original PID and all ten Git watches.
W-006 In progress (AC-3). Normal waiting produced a failed start in the
journal every minute. Replace that retry with an interruptible wait before
permanent startup. Retest the client handoff and upgrade only the exact
initial files while the unit is waiting. Do not stop an active daemon.

W-006 Resolved. The final Type=exec worker polls native mode every minute,
logs the wait once and holds no MCP connection. In the final isolated user
manager trial, the real wait interval elapsed, the daemon became permanent,
both Git scans passed, the offline symbol appeared, and the unchanged
generation remained stable. Both temporary units and their tree were removed.
The user files matched the first deployment before replacement. Only the
pending retry was stopped. Final installed hashes are in [RESULT.md](RESULT.md).

W-004 In progress. Startup is enabled and the worker is active. All ten
existing watches and indexed file hashes passed live checks. The original
daemon still has clients. The installed worker owns the next action after
natural disconnect. Confirm native permanent status and the ten-project
registration receipt at the next session using the [guide](../../docs/codebase-memory-installation-and-lifecycle.md#install-and-check).

## Standing limits

Preserve the plan’s acceptance and recovery requirements. No operational
authority carries forward from a dated record.

## Portfolio

```json
{
  "schema": 1,
  "project": "cbm-startup",
  "owner": "homelab-docs",
  "status": "blocked",
  "last_reconciled": "2026-12-19",
  "next_action": "W-004",
  "blocked_by": [
    "W-004 waits for natural client disconnect"
  ],
  "decisions": [],
  "reviews": []
}
```
