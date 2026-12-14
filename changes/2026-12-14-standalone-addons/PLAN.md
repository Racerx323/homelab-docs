# Standalone add-ons on Ubuntu WSL

## Scope and baseline

Headroom Desktop 0.9.71 owns five add-ons. Keep its proxy, compression,
MCP and unrelated hooks. Preserve Codex's standalone Serena and CBM,
native Chisle plugin and RTK. Retire Claude integration without installing
replacements. Do not alter native Windows integrations or repository indexes.

## Acceptance

- AC-1. Back up the wrapper, add-on controls, ownership records and client
  files outside discovery. Qualify a standalone local converter first.
- AC-2. Retire five integrations individually, verify Codex and shell
  selection, check Claude removal and preserve unrelated configuration.
- AC-3. Check ownership after Desktop restart and WSL restart, including
  [CBM startup](../2026-12-14-cbm-startup/WORK.md) and ten watches.
- AC-4. Update the lifecycle and tool inventory and run repository checks.

## Recovery and boundaries

Verify hashes before edits. Restore affected entries from the private
snapshot on regression. Avoid stopping unrelated workloads. Restart Ubuntu
only with a usable recovery and verification path. No publication.

## December 14 follow-up

After the user uninstalled all five add-ons, restore standalone Chisle
from the verified snapshot and remove the inactive add-on archives,
extracted files and unused restore lock. Preserve core downloads and
backups. Restore configuration from the pre-repair snapshot if validation
fails. A future add-on installation would need fresh downloads.
