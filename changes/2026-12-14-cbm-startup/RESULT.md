# CBM startup result

Partial. The startup service is installed and enabled. The existing live
session still owns the daemon. No clients were disconnected.

## Acceptance

- AC-1 passed. Two isolated systemd trials exercised the handoff, startup,
  offline edits, retained watches and zero-client operation. The final
  [worker](../../scripts/cbm-startup.py) used the full wait interval.
- AC-2 passed. Eleven tests, user unit verification, pre-commit and relative
  links passed. The [toolstack](../../docs/development-tool-stack.md#codebase-memory-indexing-and-agent-workflow)
  records shell selection separately from the absolute service path.
- AC-3 partial. The installed files matched source and the ten existing
  Git watches and hashes passed. Live permanent mode and its registration
  receipt await client exit. No WSL reboot was attempted.

## Installed files

Preparation base `72e75664fd133266e8e18dead97ab977afc8257f` plus these working
tree inputs. SHA-256 values identify the installed copies.

| File | SHA-256 |
| --- | --- |
| cbm-startup.py | `b60107b3a386c46276b5ebb617399dc8ddfb330fd7ab029f6ca76d789ac0196e` |
| cbm-daemon.service | `2a918b60c6b912b690a241be9518524f32cabeb8824069ae799744e7e97badcb` |
| cbm-register.service | `817e615bb74bcb8be890d318d96034a9ffd1e9ecf325b5b61d3871d212ecdbce` |

## Recovery and follow-up

The first retry policy logged a failure each minute. It was replaced during
the wait. No daemon rollback was needed. The [ledger](WORK.md) tracks final
verification. The [lifecycle guide](../../docs/codebase-memory-installation-and-lifecycle.md#pause-or-remove-startup)
covers removal and return to session-managed operation.
