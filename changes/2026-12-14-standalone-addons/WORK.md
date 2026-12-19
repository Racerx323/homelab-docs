# Add-on migration ledger

## Current position

Chisle restored and inactive downloads removed. Ubuntu restart verification remains pending.

## Next action

W-003. Aaron to review the Windows handoff before any separately authorized WSL restart.

## Tasks and findings

The initial entries below precede the later dispositions in the execution record. W-003 remains blocked for the WSL transition.

- W-001 In progress (AC-1). Capture original wrapper before Headroom removes it.
  Verify an isolated converter with synthetic documents and rejected inputs.
- W-002 Open (AC-2). Resolve overlapping hooks, managed PATH blocks, Claude
  entries and stale Serena ownership while protecting standalone registrations.
- W-003 Open (AC-3). Determine restart path and continuity. Verify proxy,
  enabled add-ons, persistent watches and clients after each transition.
- W-004 Open (AC-4). Align guides with verified versions and remaining limits.

## Execution record

User approved all five migrations and restarts on December 14. Claude is
unused. Preserve dormant managed payloads unless supported removal is available.

W-001 observation. Verified 18 files under the private user state backup
`standalone-addons/20261214T164609Z`. Installed uv-managed 0.1.9 with PDF,
DOCX, PPTX, XLSX and XLS extras. Test the new entrypoint against synthetic
content and fail explicitly for unsupported legacy DOC and PPT rather than
letting binary input fall through to text. Keep the old shim in backup.

W-001 Resolved. The guarded wrapper converted synthetic PDF, DOCX, PPTX,
XLSX and XLS with a shadow module present. Ten invalid inputs were refused,
including DOC and PPT. The latter two require conversion elsewhere first.

W-002 In progress. Disabled MarkItDown, Serena, CBM, RTK and Chisle individually
through the Desktop add-on controls. Compared files after each operation.
Claude's two MCP entries and RTK hook disappeared. Clean shells now prefer
both standalone binaries. Chisle disable also removed the Codex cache and
enable flag. Restore only those verified bytes. Remove the stale Codex
Serena ledger entry and obsolete Claude Chisle setting. Preserve the proxy.

W-002 Resolved before restart. Restored only the original Chisle plugin bytes
and config entry. Fresh app-server returned four enabled skills with no errors.
Removed the stale ownership record and Claude setting after verifying
identities. Headroom UI showed all five disabled. Proxy health returned 200.

W-003 In progress. Use the Ubuntu tray Quit action then relaunch the package.
Check listener and fresh client state. This session itself runs in Ubuntu.

W-003 observation. Tray Quit required a confirmation dialog. Confirmed it
and relaunched Desktop with a transient user service. Both new listeners
passed health and readiness. Codex configuration matched the original
semantically, hooks matched minus the managed RTK hook and all five controls
remained disabled. The Ubuntu app-server and both CBM clients are in the
distribution to be terminated. A restart here would kill the running change
and its observation channel. Provide a Windows terminal handoff and verify
from Ubuntu before reconnecting Codex.

W-002 Resolved. Fresh Codex discovery still found four enabled skills.
A new standalone Serena handshake returned 2.1.0. RTK emitted no rewrite
with an incomplete test event. With the required default permission mode
it rewrote the synthetic Git status command. The standalone hook is the
only RTK hook and the other hook groups match the backup.

W-003 Blocked for the WSL transition only. Run the [restart procedure](../../docs/standalone-addons.md#restart-checks)
from Windows after closing Ubuntu work. Both active CBM clients and this
Codex process run inside the Ubuntu distribution. Record the permanent
mode, registration summary and post-reconnect checks in the linked startup
ledger. No unattended shutdown has been scheduled.

W-004 In progress. Check the new ownership guide, lifecycle references,
tests and inventory against the final state.

W-004 Resolved. All 12 repository unit tests, local file links, source
comparison, whitespace checks and full pre-commit suite passed, including
Mermaid validation and explicit checks of new files. The parent workspace
gave no vexp verification result. All ten graphs reported ready, watched
and scanned with Git under the existing daemon after the Desktop restart.

W-005 In progress (AC-2). After the user uninstalled all five add-ons,
fresh Codex discovery found no Chisle skills. Restore only the verified
plugin and its two missing tables. Require four enabled skills and unchanged
unrelated configuration. The user approved removing inactive add-on downloads.
Check the exact file set before removal and preserve core runtime downloads.

W-006 In progress (AC-4). Replace claims about retained installations in
the guides and global instructions. Check links, tests and repository hooks.

W-005 Resolved. The saved Chisle 3.14.2 checkout passed Git integrity
checks at revision `904811c85e1a34b466af3daf7dc97e536fbb41b1`.
The installation receipt matched that revision. All 3,652 copied files
matched by SHA-256. The original configuration matched its saved digest.
Only the two Chisle tables changed in Codex configuration. Fresh discovery
reported four enabled skills and zero errors. The private pre-repair
snapshot is under `standalone-addons/pre-repair-g64l9x9r`.

Removed eight inactive download files and two empty extraction directories.
Preserved the runtime lock, Python archive and Headroom wheel. Both ports
returned HTTP 200 for health and readiness. Global instructions now refer
to standalone RTK and Serena. The workspace already selects Chisle by name.

W-006 Resolved. Updated the inventory, Desktop guide and standalone
lifecycle and recovery instructions. All 12 unit tests passed. Local links
in the migration records and ownership guide resolved. Scoped pre-commit
checks passed, including Markdown lint and Gitleaks. The parent workspace
is outside Git, so vexp returned no verification or impacted tests.

W-007 Resolved. Removed the unused client configuration, generated hooks
and direct backups from the account, workspace and ten repositories.
The [tool inventory](../../docs/development-tool-stack.md) records the
vexp opt-out. Verified the effective decision at all eleven roots and
compared other agent approvals with the original settings. The nine
repositories tracking generated files showed 36 deletions. Scoped Git
checks and personal skill repository checks passed. Parent vexp verification
was unavailable outside Git. Preserved Cline, upstream provenance, shared
usage data and historical recovery evidence.

## Standing limits

Preserve the plan’s acceptance and recovery requirements. No operational
authority carries forward from a dated record.

## Portfolio

```json
{
  "schema": 1,
  "project": "standalone-addons",
  "owner": "homelab-docs",
  "status": "blocked",
  "last_reconciled": "2026-12-19",
  "next_action": "W-003",
  "blocked_by": [
    "W-003 requires a Windows-side handoff"
  ],
  "decisions": [
    "W-003 Aaron to choose an attended WSL restart window"
  ],
  "reviews": []
}
```
