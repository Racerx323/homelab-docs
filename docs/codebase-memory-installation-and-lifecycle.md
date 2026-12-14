# Codebase Memory installation and lifecycle for Codex

Codebase Memory (CBM) supplies local code graphs to Codex. Use vexp for initial
orientation, CBM for unresolved structural questions, and Serena for targeted
symbol reads and edits. Current source remains authoritative when an index has
missing or stale coverage.

## Installed state

Standalone 0.13.0 uses the upstream portable amd64 archive on Ubuntu 24.04.
The standard archive requires glibc 2.43. The portable archive digest matched
the GitHub release asset, and the installed executable matched the extracted file.

| Component | Selection |
| --- | --- |
| Executable | `$HOME/.local/bin/codebase-memory-mcp`, a symlink to the selected release |
| Release directory | `$HOME/.local/share/codebase-memory-mcp/releases/0.13.0` |
| Updater and notices | Release-owned `install.sh`, `LICENSE`, and `THIRD_PARTY_NOTICES.md` beside the executable |
| Codex registration | Existing `codebase-memory` server in `$HOME/.codex/config.toml` |
| Cache and settings | `$HOME/.cache/codebase-memory-mcp`; directory mode `0700` |
| Personal skill | `$HOME/.agents/skills/codebase-memory`; complete bundle deployed from `personal-codex-skills` |
| Workspace instructions | `$HOME/code/AGENTS.md`; existing discovery order retained |
| Shell selection | [December 14 shell checks](development-tool-stack.md#codebase-memory-indexing-and-agent-workflow) selected the standalone copy after [add-on migration](standalone-addons.md). Use `$HOME/.local/bin/codebase-memory-mcp` for the standalone tool. |
| Rollback snapshot | Private `$HOME/.local/share/codebase-memory-mcp/maintenance/20261210-tools.CXaYz2ap` |
| Qualification evidence | Private `$HOME/code/.local-evidence/codebase-memory-upgrade-2026-11-04` |

The portable archive SHA-256 is
`1d5faa15a19db9237fc5ccba5820f9c8c097b9e5001e28e99df7af98614c7681`.
The installed executable SHA-256 is
`5de0b8c9dcf511fe1960c5f42f1b06f3bb9426a3a1beb5e7b3c7bb12567b090e`.
The private maintenance directory preserves the quiescent 0.12.1 cache, shell
startup files, Codex configuration and personal skill for rollback. The previous
executable remains in its release directory.

## Headroom ownership

The [December 14 migration](standalone-addons.md) removed the add-on
and bundled binary. Use the absolute standalone path and
its own cache. Keep the Codex entry outside Headroom's ownership ledger.

The inspected Headroom Python graph watcher resolves CBM through PATH and can
invoke fast-mode indexing. Its presence does not establish that it is active.
After Headroom updates or configuration regeneration, check for unexpected CBM
callers and ownership drift. Do not run a Headroom watcher alongside the native
CBM watcher without deliberately qualifying the shared configuration.

This integration targets Codex in Ubuntu on WSL. The migration left native
Windows Codex configuration unchanged.

## Codex and runtime configuration

The configuration preserves the existing server name and avoids duplicate
`codebase-memory` and `codebase-memory-mcp` registrations:

```toml
[mcp_servers.codebase-memory]
command = "/home/aaron/.local/bin/codebase-memory-mcp"
args = []
enabled = true
startup_timeout_sec = 30
tool_timeout_sec = 300

[mcp_servers.codebase-memory.env]
CBM_CACHE_DIR = "/home/aaron/.cache/codebase-memory-mcp"
CBM_ALLOWED_ROOT = "/home/aaron/code"
```

No global `cwd` is pinned. A session opened inside a repository keeps its own
working directory. A session opened at `$HOME/code` must select the target graph
by canonical repository root and use its returned project name.

The allowed root confines indexing to the development workspace. It does not
exclude private subdirectories within that workspace or sandbox every MCP
operation. Keep repository ignore rules accurate and inspect coverage when
relying on excluded files. Derived indexes stay in the private cache; normal
indexing uses `persistence=false` so it does not export a graph into a repository.

| Runtime setting | Value | Reason |
| --- | --- | --- |
| `auto_index` | `false` | Avoid automatically indexing the multi-repository parent and its evidence directories |
| `auto_watch` | `true` | Allow session roots and successfully indexed targets to register |
| `watcher_enabled` | `true` | Refresh registered projects after Git working-tree changes |
| `watch_non_git` | `false` | Avoid repeated directory scans for non-Git roots |

New repositories are indexed explicitly. Existing graphs remain queryable, but
querying one does not itself register a watch. Check `index_status` when freshness
matters. With both switches enabled, an active MCP session can register a
successful explicit `index_repository` target even from a parent workspace.
Inspect `watch.watched` and the reported reason when false. For a Git target,
check for `strategy: git` and a first `last_scan_at` after any pending state.
Verify changes against source. A successful index alone proves no ongoing
refresh. Recheck the [release settings](https://github.com/DeusData/codebase-memory-mcp/blob/297cc707df4ec53f54e3abfe4e73713f545602a4/docs/CONFIGURATION.md#L92-L125)
on upgrade.

On December 14, an isolated 0.13.0 session in a non-Git workspace below
home tracked a child repository through a symbol rename and restoration.
A separate run from the temporary home itself reported `not_session_project`.
Check the actual session and target before relying on automatic refresh.

For a CLI refresh, pass the same cache environment as above and an explicit root:

```bash
"$HOME/.local/bin/codebase-memory-mcp" cli index_repository \
    --repo-path "$HOME/code/homelab-docs" --mode full --persistence false
"$HOME/.local/bin/codebase-memory-mcp" cli index_status \
    --project "$HOME/code/homelab-docs" --format json
```

A one-shot CLI refresh does not register a watch. Use the connected MCP
session for explicit indexing. The [user services](#automatic-watch-registration)
restore watches at user-manager startup without keeping Codex open.

Manual maintenance must address the same cache as Codex:

```bash
export CBM_CACHE_DIR="$HOME/.cache/codebase-memory-mcp"
export CBM_ALLOWED_ROOT="$HOME/code"
"$HOME/.local/bin/codebase-memory-mcp" --version
"$HOME/.local/bin/codebase-memory-mcp" config list
```

No `CBM_RUNTIME_DIR` override was needed. Keep the cache and rendezvous on the
Linux filesystem. If an override becomes necessary, configure it consistently
for the CLI, MCP frontends, and any hooks: cache selection does not relocate
the rendezvous. Native CBM coordination rejects incompatible active versions,
builds, or canonical cache roots.

## Automatic watch registration

The [daemon unit](../systemd/user/cbm-daemon.service) runs when the WSL user
manager reaches `default.target`. The [startup helper](../scripts/cbm-startup.py)
starts permanent CBM and checks the mode. An existing session-managed daemon
keeps its clients. The helper checks again every 60 seconds without holding an MCP
connection or blocking the login target. Close the
owning Codex sessions normally to allow the handoff. Never stop an active
daemon merely to clear this message.

The [registration unit](../systemd/user/cbm-register.service) runs once after
permanent startup. It pages through registered projects in the standalone
cache. Each root must be a canonical, non-hidden Git checkout directly under
`$HOME/code`. It rejects symlinks, linked worktrees and mismatched identities.
New repositories still need one authorized explicit index. The parent
workspace and evidence storage stay outside the index.

For an unwatched project the helper briefly opens a repository-rooted MCP
session. CBM [retains the watch](https://github.com/DeusData/codebase-memory-mcp/blob/297cc707df4ec53f54e3abfe4e73713f545602a4/src/daemon/application.c#L582-L614)
after disconnect. Registration waits for a Git scan and a ready graph and
compares recorded SHA-256 values with the working tree. If indexed content
still differs after 15 seconds, it requests one full refresh for that project
with `persistence: false` and verifies again. The watcher handles newly
added files. Hash checks cover recorded paths only. Continue checking
coverage and current source. A failed project appears in the journal and
fails registration without stopping the daemon.

### Install and check

Use the reviewed homelab-docs checkout. Compare existing destinations and
back up any previous owned files before replacing them. Do not overwrite
unrelated files. The helper requires system Python 3.11 or newer and Git.
Keep the runtime and cache settings consistent with Codex.

```bash
cd "$HOME/code/homelab-docs"
install -d "$HOME/.local/libexec" "$HOME/.config/systemd/user"
install -m 0644 scripts/cbm-startup.py "$HOME/.local/libexec/"
install -m 0644 systemd/user/cbm-{daemon,register}.service "$HOME/.config/systemd/user/"
systemd-analyze --user verify cbm-daemon.service cbm-register.service
systemctl --user daemon-reload
systemctl --user enable --now --no-block cbm-daemon.service
```

Check the service, actual daemon mode and the latest registration summary.

```bash
systemctl --user is-enabled cbm-daemon.service
systemctl --user status cbm-daemon.service --no-pager
CBM_CACHE_DIR="$HOME/.cache/codebase-memory-mcp" CBM_ALLOWED_ROOT="$HOME/code" \
    "$HOME/.local/bin/codebase-memory-mcp" daemon status
journalctl --user -b -u cbm-daemon.service -u cbm-register.service -n 40 --no-pager
```

Expect permanent mode, a Git scan for each project, equal registered and
verified counts and zero failures. The daemon unit stays active (exited).
The registration unit normally becomes inactive. While waiting for clients,
the unit reports active (running) and the journal records the wait once.
For registration failures,
inspect the failing project and the configured switches. Correct the cause
and run `systemctl --user start cbm-register.service` against the permanent
daemon. A manually restarted daemon loses its watches and needs this same
step. If startup itself failed, inspect the
daemon journal and run `systemctl --user start cbm-daemon.service` after
correcting the problem. The startup units do not monitor crashes or keep WSL running after
shutdown. Check native status even when systemd reports success.

### Pause or remove startup

Before maintenance, disable startup with
`systemctl --user disable cbm-daemon.service`. If the journal shows a wait and native status still
reports session-managed mode, stop the pending unit. Let registration finish and close CBM clients before
stopping the active unit. With the cache environment above, run
`"$HOME/.local/bin/codebase-memory-mcp" daemon stop` and
`systemctl --user stop cbm-daemon.service`. Verify native status before
touching the cache. For removal, retire only the three verified user files
listed above and run `systemctl --user daemon-reload`. The next Codex session
can use session-managed CBM with the existing cache.

Review the helper on every CBM upgrade. It relies on 0.13.0 daemon status,
MCP JSON fields, registration behavior and the read-only SQLite
`projects` and `file_hashes` schema. Repeat the offline-edit and unchanged
repository checks before re-enabling startup. Keep UI settings unchanged.

## Skill and agent instructions

The personal skill adapts upstream graph-query and coverage guidance to this
workspace. Its maintained [source bundle](../../personal-codex-skills/skills/codebase-memory/SKILL.md)
and [skill maintenance guide](../../personal-codex-skills/docs/codebase-memory.md)
live in `personal-codex-skills`, with attribution, the upstream license notice,
sanitized evaluation cases, and deployment hashes. The complete reviewed bundle
is copied to `~/.agents/skills/codebase-memory`, preserving `~/.codex/skills` for
Codex-managed content. It adds no lifecycle hooks or graph agent profiles.
The existing GitKraken, RTK, Serena, Headroom guard, and vexp hooks remain intact.

Workspace rules require selecting the graph by `root_path`, checking status,
batching evidence-path coverage checks, following pagination, and reading source
for incomplete or uncertain coverage. Empty results cannot establish absence,
dead code, or complete impact. Do not repeat orientation already answered by
vexp, and retain required repository checks.

Do not run upstream's broad automatic client integration against the real home
directory. It would add its own server name, place the skill under Codex's
managed skill root, and install hooks and graph agent profiles. The binary
installer uses `--skip-config`; personal integration is maintained explicitly.

Restart or reconnect the Codex MCP client after changing registration. Installing
a skill on disk does not prove an existing conversation discovered it. Confirm
the fresh client's server version, tool availability, and skill discovery.

## Qualification

The migration qualified a fresh MCP process independently of the disabled
connection in the original chat. It reported version 0.12.1 and all 17 tools.
Serena's existing `homelab-docs` project remained ready and returned shell symbols.

### November 4 completion

All ten preserved repository graphs completed full-mode indexing and reported
ready with November 4 generations. The disposable qualification graph was
deleted afterward, leaving the original ten projects. A repository-rooted MCP
session passed the watcher edit and restoration checks. The earlier test from a
different root returned `not_session_project` on 0.12.1. These November
observations apply to that release.

| Repository | Partially parsed files | Unusable files |
| --- | ---: | ---: |
| frame-and-sample | 0 | 0 |
| homelab-dns | 6 | 7 |
| homelab-docs | 1 | 0 |
| homelab-monitoring-observability | 8 | 3 |
| homelab-network | 1 | 0 |
| homelab-notification | 0 | 0 |
| homelab-ntp | 1 | 1 |
| homelab-scripts | 1 | 0 |
| homelab-server-configs | 15 | 3 |
| personal-codex-skills | 0 | 0 |

These are the first post-upgrade rebuild's coverage counts, not a promise of
complete parsing or a comparison against identical source at the previous
installation date. Exact-path checks confirmed that the server-configs serving
health script remains partially parsed, and its tmpfiles configuration and
Nautobot image-build service template remain unusable to the parser. Read their
source directly when they matter.

A fresh Codex app-server discovered exactly one enabled personal `codebase-memory`
skill at the intended path and initialized the configured server with all 17
tools. Both fresh login and interactive shells selected the standalone binary.
The existing hooks were byte-identical to the backup; parsed Codex configuration
was unchanged outside the CBM table. Headroom's proxy remained running without
its optional `--code-graph` watcher, and its retained CBM binary was unchanged.

The original IDE conversation was not restarted during installation. Reload or
reconnect that client to use the new tools there. Native MCP operation, fresh
Codex discovery, parser coverage, and reconnection of an existing IDE client are
separate acceptance checks.

## Maintenance lifecycle

### Routine use and release review

Before a task relies on graph evidence, inspect the selected project's status
and freshness. Batch exact evidence paths into `check_index_coverage`, then read
current source for flagged ranges or uncertain scope. Reindex the affected
repository when needed; do not rebuild every repository for an unrelated edit.

Review upstream stable releases monthly and after a relevant parser, daemon,
installer, or integration bug. This is a manual maintenance cadence; no scheduled
task or automatic updater was enabled. Use tagged release notes and source, not
main-branch feature descriptions, when deciding whether to upgrade.

After a Headroom update, verify that CBM remains uninstalled in Desktop, its ledger
does not reclaim the standalone Codex entry, and both fresh login and interactive
shells select the standalone binary. Preserve the rest of Headroom's routing.

### Prepare an upgrade

1. Select an explicit stable release. Read migration notes, configuration changes,
   parser coverage changes, and any required full rebuild. Record its source tag,
   archive digest, extracted executable digest, and available provenance.
2. Download the release and checksum material to a private staging directory.
   Verify bytes and inspect the archive member list before extraction. Never
   substitute the binary digest for the archive digest.
3. Review the tagged installer. Stage and inspect it without activating it.
   Compare the current personal skill with upstream changes; retain the workspace
   discovery order and personal skill destination.
4. [Pause startup](#pause-or-remove-startup) before closing CBM frontends.
   Stop any permanent daemon or
   extra watcher. Inspect processes to establish quiescence. The Headroom proxy
   and other MCP servers do not need to be stopped.
5. Back up the selected executable, complete cache, Codex entry, skill, shell
   blocks, and relevant Headroom records. Copy SQLite files only after writers
   stop, including WAL/SHM files; use SQLite backup APIs for an unavoidable live
   backup. Keep the prior cache sealed for rollback.

### Activate the selected release

Use an application-specific release directory. The following template assumes
the installer and selected release were already reviewed and verified; replace
the version placeholder before execution:

```bash
export CBM_CACHE_DIR="$HOME/.cache/codebase-memory-mcp"
export CBM_ALLOWED_ROOT="$HOME/code"
cbm_version=X.Y.Z
CBM_DOWNLOAD_URL="https://github.com/DeusData/codebase-memory-mcp/releases/download/v${cbm_version}" \
    bash /private/staging/install.sh \
    --dir="$HOME/.local/share/codebase-memory-mcp/releases/$cbm_version" \
    --skip-config
```

The installer downloads and verifies the selected archive before activation.
It can stop account-wide CBM sessions even with `--skip-config`. That flag skips
agent configuration, but does not prevent a shell PATH addition; inspect the
resulting shell diff and remove only a redundant version-specific entry. Preserve
the user-owned standalone block and all unrelated shell configuration.

Atomically switch `~/.local/bin/codebase-memory-mcp` to the verified installed
executable. Confirm that the installed updater and notices belong to the same
release. Keep the generic updater filename inside its application directory.
Preserve one Codex registration with the same canonical cache and allowed root.

Do not run an in-place update from an ordinary coding session. The `update`
command points to the installation script; running that script performs the
maintenance transaction. Do not assume a package manager owns this installation.

### Accept or roll back

First qualify a small repository. Confirm a fresh MCP version and tool listing,
a known symbol and call relationship against source, a source snippet,
architecture output, and exact-path coverage. In a disposable Git repository,
confirm that a controlled source edit and its restoration both reach the graph.
Delete only the disposable project's index afterward.

If release notes require rebuilding existing graphs, process the known roots
individually and record completion, generation, duration, resource problems, and
parser gaps. Check previously partial or unusable files explicitly. Count changes
alone do not establish improvement or regression. Recheck Codex after a fresh
connection, verify skill discovery, and compare unrelated configuration and hooks
with the backup.

After qualification, re-enable the reviewed [user services](#install-and-check)
and verify permanent mode and all watches. For rollback, pause startup again,
close the new frontends and daemon, switch the executable and Codex
entry back, and restore the previous cache as a unit. Do not open upgraded indexes
with an older binary. Returning to Headroom would require explicitly
reinstalling the add-on and retiring standalone routing first. Verify an old-version
handshake and a source-backed query before declaring recovery complete.

### Retention and removal

Retain the preceding release and its matching cache backup until the new release
passes native MCP checks and a fresh Codex session, then through at least one
normal development cycle. Review backup retention at the next maintenance event.
Delete old caches and binaries deliberately, after confirming which executable
the launcher selects; do not prune active SQLite files or private logs by name
pattern alone.

To remove standalone CBM, [remove startup](#pause-or-remove-startup),
disable its Codex entry and disconnect its
frontends. Remove only the owned personal skill, standalone shell blocks, launcher
symlink, and inactive release directories. Preserve graph caches by default.
Re-enabling Headroom is a separate integration decision. Upstream's broad
uninstaller does not define ownership of this manually adapted configuration.

## Sources

- [Standalone 0.13.0 release](https://github.com/DeusData/codebase-memory-mcp/releases/tag/v0.13.0)
- [Upstream v0.12.1 release and rebuild requirement](https://github.com/DeusData/codebase-memory-mcp/releases/tag/v0.12.1)
- [Tagged installer](https://github.com/DeusData/codebase-memory-mcp/blob/297cc707df4ec53f54e3abfe4e73713f545602a4/install.sh)
- [Tagged runtime configuration](https://github.com/DeusData/codebase-memory-mcp/blob/297cc707df4ec53f54e3abfe4e73713f545602a4/docs/CONFIGURATION.md)
- [Tagged Codex integration and skill](https://github.com/DeusData/codebase-memory-mcp/blob/297cc707df4ec53f54e3abfe4e73713f545602a4/src/cli/cli.c)
- [Official Codex MCP configuration](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)
