# Standalone tools in Ubuntu WSL

Headroom Desktop retains the Codex provider, proxy, route guard, compression
and MCP retrieval. Leave all five add-ons uninstalled in Ubuntu.
Maintain the tools below independently.

| Tool | Owner and update procedure |
| --- | --- |
| Chisle 3.14.2 | Codex plugin `chisle@chisle` from [JayPokale/Chisle](https://github.com/JayPokale/Chisle). Review the plugin version, hooks and permissions before updating through Codex. The workspace rule selects it by name. |
| Serena 2.1.0 | [Standalone uv lifecycle](serena-installation-and-lifecycle.md). Keep one Codex server and the user reminder hooks. Preserve repository memories. |
| Codebase Memory 0.13.0 | [Standalone release, cache and startup](codebase-memory-installation-and-lifecycle.md). Check native mode and each target’s Git scan. |
| RTK 1.3.0 | [Standalone binary and hook](rtk-installation-and-lifecycle.md). Check for one absolute Codex hook and no managed PATH block. |
| MarkItDown 0.1.9 | User uv tool and the [project launcher](../scripts/project-markitdown). Upgrade the document extras together after testing a reviewed version. |

## Migration and recovery

Before changing Desktop integrations, back up the Codex configuration,
plugin directory, hooks, agent instructions, shell files and any existing
client registrations or ownership records. Keep verified copies outside
plugin discovery and Git workspaces.

In Desktop 0.9.71, disabling Chisle removed the native plugin and its
enable flag. Uninstalling it also removed the marketplace registration.
After a Desktop update or repair, check all three against the
[verified recovery record](../changes/2026-12-14-standalone-addons/WORK.md).

1. Confirm the backup's plugin version, Git revision and marketplace source.
   Restore the missing version directory under `~/.codex/plugins/cache/chisle/chisle/`
   from the verified copy. Compare file hashes before launching Codex.
2. Merge only missing `[marketplaces.chisle]` and `[plugins."chisle@chisle"]`
   tables from the saved `~/.codex/config.toml`. Preserve intervening edits.
3. In a fresh Codex client, verify that `chisle`, `chisle-audit`,
   `chisle-help` and `chisle-review` are enabled without discovery errors.
   Keep workspace instructions version-independent.

Check the standalone MCP paths, single RTK hook and user-owned instructions.
Keep the Headroom route guard and learned patterns. Check that the ownership
ledger has no stale registrations and remove any obsolete add-on hooks.

Uninstall left RTK and CBM archives and extraction directories plus a
MarkItDown restore lock in `~/.local/share/Headroom/headroom/downloads`.
Remove only confirmed inactive add-on files. Preserve the Python archive,
Headroom wheel and runtime requirements lock. Recheck file ownership if
Desktop changes its download layout.

## Local document conversion

Install from the reviewed homelab-docs checkout. Check for an existing
installation before replacing anything. The launcher expects uv's default
tool directory under the user home.

```bash
"$HOME/.local/bin/uv" tool install --python 3.13 'markitdown[pdf,docx,pptx,xlsx,xls]==0.1.9'
install -m 0755 scripts/project-markitdown "$HOME/.local/bin/project-markitdown"
cmp scripts/project-markitdown "$HOME/.local/bin/project-markitdown"
python3 -B -m unittest discover -s scripts/tests
```

Run `"$HOME/.local/bin/project-markitdown" path/to/document.pdf` from the
owning project. One regular file must resolve inside that directory. The
launcher rejects options, URLs, escaping links and unsupported formats.
Isolated Python keeps the working directory off the import path. These
checks do not sandbox document parsers. Use approved files only.

For updates, test known text in PDF, DOCX, PPTX, XLSX and legacy XLS. Check
the rejection tests and verify the text with a local shadow module present.
Legacy DOC and PPT require a modern copy. Reinstall the previous reviewed
version with its matching launcher if conversion regresses. Recheck the
[upstream extras](https://github.com/microsoft/markitdown#optional-dependencies)
and interpreter location on each update.

## Restart checks

Quit Ubuntu Headroom from its tray, confirm the dialog, then relaunch
`/usr/bin/headroom-desktop`. Verify both local ports 6767 and 6768 return
HTTP 200 on `/health` and `/readyz`. Check that all five add-ons remain uninstalled. Verify fresh Codex
discovery, one RTK hook, standalone MCP paths and both Bash modes. The
native Windows installation is independent.

Save all Ubuntu work before a WSL restart. Close Codex and VS Code WSL
clients. In Windows PowerShell, terminate only Ubuntu and start a terminal.

```powershell
wsl.exe --terminate Ubuntu
wsl.exe -d Ubuntu
```

Before reconnecting Codex, check the [startup receipt](codebase-memory-installation-and-lifecycle.md#install-and-check).
Require permanent mode, the expected registered and verified counts, and no
failures. If registering is still in progress, wait for the journal summary.
Check both shell modes and launch Ubuntu Headroom if absent.

```bash
bash -ic 'type -P rtk codebase-memory-mcp serena project-markitdown'
bash -lic 'type -P rtk codebase-memory-mcp serena project-markitdown'
```

All four paths should be under `~/.local/bin`. Verify current source and
per-project scan times before relying on the graphs.
