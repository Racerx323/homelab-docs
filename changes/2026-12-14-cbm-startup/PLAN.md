# Codebase Memory startup

## Objective and baseline

Keep registered Git projects current in WSL without persistent clients.
The December 10 [workstation change](../2026-12-10-workstation-tools/RESULT.md)
installed standalone 0.13.0. The existing daemon has active clients.

## Acceptance and execution

- AC-1. Qualify permanent startup, validated repository discovery, watch
  registration, initial scans and selective refresh with isolated native CBM.
  Reject invalid targets and report failures.
- AC-2. Check source, tests, lifecycle instructions and toolstack inventory.
- AC-3. Install reviewed user files and enable startup. Verify the daemon,
  watches and indexed source without disconnecting clients.

## Recovery and boundaries

Keep the existing cache, root, binary and client settings. Stop on an
incompatible daemon or installed file conflict. Follow the
[lifecycle guide](../../docs/codebase-memory-installation-and-lifecycle.md)
for rollback. No WSL shutdown, account-wide stop or publication.
