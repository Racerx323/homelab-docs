# Development tool stack

This inventory covers the Windows development workstation, its Ubuntu WSL2
environment, and the tools selected by the homelab repositories. Versions were
checked on December 10, 2026. Repository pins govern reproducible builds and CI.

## Workstation and editor

| Component | Installed version | Where it runs |
| --- | --- | --- |
| Windows | 10.0.26340.10147 | Host OS |
| WSL | 3.0.5.0 | Windows WSL manager |
| Ubuntu | 24.04.5 LTS | Development distribution, kernel `6.18.58.1-microsoft-standard-WSL2` |
| Visual Studio Code | 1.141.2 | Windows `code.cmd` on PATH |
| Visual Studio Code Server | 1.150.0 | Server tree selected by the WSL remote launcher |
| Codex | Desktop 26.1201.5006.0 on Windows, CLI 0.175.0 in Ubuntu | Separate installations |
| PowerShell | 7.7.1 on Ubuntu, 7.6.11 on Windows | Cross-platform shell |
| Windows PowerShell | 5.1.26100.10147 | Bundled compatibility shell |

Windows PowerShell 5.1 discovers Pester 3.4.0. PowerShell 7 on Windows also
discovers Pester 5.9.0 and 6.0.0. The Windows test workflow installs Pester
5.5.0 through 5.99.99 for its regression suite. [Windows test workflow](https://github.com/Racerx323/homelab-scripts/blob/main/.github/workflows/windows-powershell-tests.yml)

### VS Code extensions

The two extension registries contain 50 WSL entries and 59 Windows entries.
The table gives the installed manifest versions. Use the Extensions view for
the relevant host to check whether an extension is enabled for a workspace.

| Extension | WSL | Windows |
| --- | --- | --- |
| `aaron-bond.better-comments` | 3.2.0 | 3.2.0 |
| `antonreshetov.masscode-assistant` | 2.0.1 | 2.0.1 |
| `bruno-api-client.bruno` | 6.1.0 | 6.1.0 |
| `christian-kohler.path-intellisense` | 2.10.0 | 2.10.0 |
| `coderabbit.coderabbit-vscode` | 0.27.0 | 0.27.0 |
| `davidanson.vscode-markdownlint` | 0.63.1 | 0.63.1 |
| `eamodio.gitlens` | 19.7.0 | 19.7.0 |
| `ecmel.vscode-html-css` | 2.1.0 | 2.1.0 |
| `esbenp.prettier-vscode` | 12.4.0 | 12.4.0 |
| `formulahendry.code-runner` | 0.12.2 | 0.12.2 |
| `github.remotehub` | 0.66.0 | 0.66.0 |
| `github.vscode-github-actions` | 0.32.3 | 0.32.3 |
| `hashicorp.terraform` | 2.40.1 | 2.40.1 |
| `jkudo.wsl-manager` | — | 0.26.1 |
| `juniormayhe.copy-as-wsl` | 0.0.3 | 0.0.3 |
| `justinxai.wsl-reveal-explorer-pro` | 1.1.6 | 1.1.6 |
| `likec4.likec4-vscode` | 1.61.1 | 1.61.1 |
| `mdickin.markdown-shortcuts` | 0.12.0 | 0.12.0 |
| `mechatroner.rainbow-csv` | 3.24.1 | 3.24.1 |
| `mermaidchart.vscode-mermaid-chart` | 2.8.4 | 2.8.4 |
| `monokai.theme-monokai-pro-vscode` | 2.0.18 | 2.0.18 |
| `ms-azuretools.vscode-containers` | 2.5.3 | 2.5.3 |
| `ms-python.debugpy` | 2026.6.0 | 2026.6.0 |
| `ms-python.isort` | 2026.8.0 | 2026.8.0 |
| `ms-python.python` | 2026.14.0 | 2026.14.0 |
| `ms-python.vscode-pylance` | 2026.4.1 | 2026.4.1 |
| `ms-python.vscode-python-envs` | 1.46.0 | 1.46.0 |
| `ms-vscode-remote.remote-ssh` | — | 0.128.0 |
| `ms-vscode-remote.remote-ssh-edit` | — | 0.87.0 |
| `ms-vscode-remote.remote-wsl` | — | 1.104.7 |
| `ms-vscode-remote.vscode-remote-extensionpack` | — | 0.26.0 |
| `ms-vscode.azure-repos` | — | 0.40.0 |
| `ms-vscode.cmake-tools` | 1.25.10 | 1.25.10 |
| `ms-vscode.cpp-devtools` | 0.8.1 | 0.8.1 |
| `ms-vscode.cpptools` | 1.35.6 | 1.35.6 |
| `ms-vscode.cpptools-extension-pack` | 1.5.1 | 1.5.1 |
| `ms-vscode.cpptools-themes` | 2.0.0 | 2.0.0 |
| `ms-vscode.makefile-tools` | 0.12.17 | 0.12.17 |
| `ms-vscode.notepadplusplus-keybindings` | 1.0.7 | 1.0.7 |
| `ms-vscode.powershell` | 2025.4.0 | 2025.4.0 |
| `ms-vscode.remote-explorer` | — | 0.5.0 |
| `ms-vscode.remote-repositories` | 0.44.0 | 0.44.0 |
| `ms-vscode.remote-server` | — | 1.5.4 |
| `ms-vscode.vscode-chat-customizations-evaluations` | 1.0.9 | 1.0.9 |
| `ms-vscode.vscode-serial-monitor` | 0.13.1 | 0.13.1 |
| `openai.chatgpt` | 26.1204.51411 | 26.1204.51411 |
| `openai.codex-audio` | 26.1204.51411 | 26.1204.51411 |
| `redhat.vscode-yaml` | 2.0.0 | 2.0.0 |
| `rfsales.pagepilot` | 0.0.9 | 0.0.9 |
| `ronaldosena.arduino-snippets` | 1.0.2 | 1.0.2 |
| `saoudrizwan.claude-dev` | 4.1.28 | 4.1.28 |
| `sayedabdulkarim.origami-vscode` | 0.0.2 | 0.0.2 |
| `streetsidesoftware.code-spell-checker` | 4.10.0 | 4.10.0 |
| `tyriar.windows-terminal` | — | 0.7.0 |
| `usernamehw.errorlens` | 3.30.0 | 3.30.0 |
| `vexp.vexp-vscode` | 3.5.6 | 3.5.5 |
| `vscode-icons-team.vscode-icons` | 13.0.0 | 13.0.0 |
| `yzane.markdown-pdf` | 2.2.0 | 2.2.0 |
| `yzhang.markdown-all-in-one` | 3.6.3 | 3.6.3 |

## Ubuntu development tools

| Work | Installed tools | Source or selection |
| --- | --- | --- |
| Version control and hooks | Git 2.43.0, GitHub CLI 2.45.0, pre-commit 3.6.2 | Ubuntu packages |
| Shell development | ShellCheck 0.9.0, shfmt 3.8.0, Bats 1.10.0 | Ubuntu packages. Use the owning repository’s formatting options. |
| Structured data | yamllint 1.33.0, jq 1.7.1, Mike Farah yq 4.53.3, check-jsonschema 0.37.4 | Ubuntu packages for yamllint and jq, user-local yq, pipx for check-jsonschema |
| Workflows and Markdown | actionlint 1.7.12, markdownlint-cli2 0.24.2 | Both commands resolve under `~/.local/bin`. The Markdown linter uses the user-local npm prefix and is available across NVM versions. |
| Containers and security | Podman 4.9.3, Skopeo 1.13.3, Gitleaks 8.16.0, Trivy 0.77.0 | Debian package records in Ubuntu. Use rootless Podman for builds and Compose projects. |
| Infrastructure | Terraform 1.17.3, TFLint 0.63.1, terraform-docs 0.24.0 | Packaged Terraform, user-local TFLint and terraform-docs |
| Automation and backups | ansible-core 2.21.3, Backblaze B2 CLI 4.7.1 | Separate pipx environments |
| Credentials | Doppler 3.77.1 | Command-scoped credentials for tools such as Erode |
| Development assistants | Codex 0.175.0, Copilot CLI 1.0.124, CodeRabbit CLI 0.7.6 | Codex standalone release, Copilot and CodeRabbit executables in `~/.local/bin` |
| Node-based tools | LikeC4 1.61.1, Erode 0.11.2, harness-score 1.12.5, vexp-cli 3.5.6, Gemini CLI 0.73.0 | Packages in the active NVM prefix |
| Language runtimes | Python 3.12.3, Go 1.27.4, Node.js 27.0.0-alpha.0.3.0 | System Python and Go, NVM-selected Node |
| Package managers | pipx 1.4.3, uv and uvx 0.13.8, NVM 0.40.5, npm 12.2.3 | NVM’s default alias is `node`. Global npm packages depend on the selected prefix. |

### Diagrams, browser testing, and CI pins

The user-local npm prefix supplies `mmdc`, `playwright-cli`, and
`markdown-link-check` under `~/.local/bin`. LikeC4 comes from the active NVM
prefix. Check launcher selection with `type -P` in the consuming shell.

| Tool | Workstation | Repository requirement |
| --- | --- | --- |
| Mermaid CLI | User-local CLI 12.2.0 | The wrapper requires 12.2.0. CI reads the version file and installs that release under Node 26.4.0. [Version pin](../.mermaid-version) · [Renderer](../scripts/mermaid-tool.sh) |
| LikeC4 | CLI 1.61.1 | CI installs 1.59.1 under Node 26.4.0. [LikeC4 workflow](../.github/workflows/likec4.yml) |
| Playwright CLI | User-local CLI 0.1.26 | Its browser manifest requests Chromium revision 1259. The default WSL cache supplies that revision for Chromium and its headless shell. |
| markdown-link-check | User-local CLI 3.15.0 | Check launcher availability before running local link validation. |

Use the owner guides for [Mermaid](mermaid-installation-and-configuration.md),
[LikeC4](likec4-installation-and-configuration.md), and
[Erode](erode-installation-and-configuration.md). Browser lifecycle checks
are maintained with the [Playwright skill](https://github.com/Racerx323/personal-codex-skills/tree/main/evals/playwright-cli).

For a standalone CLI update, stage the reviewed npm release in a private
prefix first. Keep the live npm prefix at `$HOME/.local` across NVM changes.
Use the CLI package's own Playwright browser installer to select Chromium
and its headless shell. Set `PLAYWRIGHT_SKIP_BROWSER_GC=1` during the
transition to preserve older revisions. Verify the manifest, executable
and running browser version. The December 14 deployment retained 1255
for rollback. Follow the [lifecycle procedure](https://github.com/Racerx323/personal-codex-skills/blob/main/evals/playwright-cli/README.md)
before changing the CLI, skill or cache. The MCP server is independent.

### Playwright MCP on WSL

Select Chromium explicitly in the existing `[mcp_servers.playwright]`
section of `~/.codex/config.toml`. The default Chrome launch failed on
this workstation because Google Chrome was absent.

```toml
[mcp_servers.playwright]
command = "npx"
args = ["-y", "@playwright/mcp@latest", "--browser", "chromium"]
```

Check the effective arguments with `codex mcp get playwright`. Start a
fresh Codex session and ask Playwright MCP to list tabs in a new isolated
browser context. An empty browser showing `about:blank` confirms startup.
Close the test context. A running connector may retain its old arguments.

If startup fails after an update, check the browser revision requested
by the MCP package against the WSL browser cache. Avoid hardcoding a
revision path or changing the standalone CLI to repair the connector.

### Kuma CLI on WSL

The user-local `kuma` executable reports 2.0.0. This client cannot decode
the fleet’s native NTP monitor type when listing monitors. Use the dashboard
for fleet administration until a compatible client has been verified. The
monitoring repository owns the [Kuma operations guide](https://github.com/Racerx323/homelab-monitoring-observability/blob/main/uptime-kuma/docs/OPERATIONS.md).

## Editor and agent integration

### MCP discovery

The December 29 Ubuntu configuration includes these registrations.
Use the active client’s tool list to check availability for the task.
Plugin-managed tools can also appear in a session.

| Task | Registered servers |
| --- | --- |
| Code navigation and context | `vexp`, `codebase-memory`, `serena`, `headroom` |
| Architecture, version control and findings | `likec4`, `GitKraken`, `coderegistry` |
| Documentation and browser work | `context7`, `firecrawl`, `playwright` |
| Sites, notes and mail | `divi`, `evernote`, `proton_mail` |
| Read-only monitoring | `netdata` — [Cloud MCP, Doppler helper and dashboard fallback](../../homelab-monitoring-observability/netdata/docs/CODEX_MCP.md) |
| Notification evidence | `discord` — [single-channel history, Doppler setup and recovery](../../homelab-notification/discord/README.md). W-043 verified recent and historical reads. Start with five items. |

Follow the [discovery rule](../../personal-codex-skills/templates/engineering-methodology.md#mcp-discovery-and-credentials)
and workspace order. Check the intended account and target with a bounded
read only when authorized. Use the service guide for authentication.
Keep raw configuration and credential values private. For local launchers,
compare the configured executable with `type -a <command>` in the shell.

Codex added Firecrawl as a global MCP server. Run `codex mcp get firecrawl` in Ubuntu to verify that the server is enabled and uses Streamable HTTP at
`https://mcp.firecrawl.dev/v2/mcp-oauth`.

### Codebase Memory indexing and agent workflow

The shared vexp workspace lives under `~/code/.vexp`. Codex launches vexp
using the active workstation’s Node 27.0.0-alpha.0.3.0 installation. Use vexp for initial repository orientation,
then Codebase Memory for unresolved questions about callers, dependencies, or
architecture. Match the indexed repository’s absolute root and check freshness
before relying on its graph. After explicit indexing from a parent session,
check each target’s `index_status.watch` for registration and scan state.
Use Serena for targeted symbol work. Skip repeat searches when the answer
is already in hand. For named files, configuration or literal matches, use
the owning checkout directly.

Keep `/.local-evidence/` and `/.local-workspaces/` in the workspace
`.vexpignore`. If a search returns a receipt or temporary copy, check
the owning source, refresh the index and verify exclusions. An empty
workspace result cannot establish that a component has no consumers.

For cross-checkout verification, collect reviewed paths from each owner
including new files. Pass them to vexp `verify_done` through its `files`
array relative to the workspace. Compare returned paths before claiming
coverage. The parent has no Git index. Keep it that way. Check deletions
and unsupported files in the owning repository. If a client cannot pass
paths, consolidate owner checks and state the coverage limit.

After vexp upgrades, check `~/.vexp/agent-consent.json`. Keep `Claude Code`
in `never` and remove any workspace override for that agent. An explicit
workspace approval takes precedence over the global setting. Preserve Codex
and Cline approvals. Cline uses the legacy extension ID listed above.

WSL user startup uses `cbm-daemon.service` to start permanent Codebase Memory
and `cbm-register.service` to restore watches for registered repositories.
An existing session-managed daemon delays activation until its clients close.
The [startup and verification guide](codebase-memory-installation-and-lifecycle.md#automatic-watch-registration)
covers `~/.local/libexec/cbm-startup.py`, journal checks, selective refresh,
upgrade precautions and rollback. Check native status for the actual mode.

Codex selects standalone Codebase Memory 0.13.0 at
`~/.local/bin/codebase-memory-mcp`. The workspace selects standalone RTK 1.3.0
at `~/.local/bin/rtk`. Fresh login and interactive Bash shells selected both
standalone binaries after the December 14 migration. Check both with
`type -a codebase-memory-mcp rtk` after Desktop updates.
Headroom Desktop 0.9.71 manages its own runtime, headroom-ai 0.45.0.
See the [Codebase Memory](codebase-memory-installation-and-lifecycle.md),
[RTK](rtk-installation-and-lifecycle.md), and [Headroom](extraheadroom-wsl2.md) guides.

### Standalone Ubuntu add-ons

Headroom Desktop's Chisle, Serena, Codebase Memory, MarkItDown and RTK
add-ons are uninstalled. The [ownership and upgrade guide](standalone-addons.md)
covers the native Chisle plugin, uv tools and executable selection. The
document reader is `~/.local/bin/project-markitdown` backed by MarkItDown
0.1.9.
Book-to-Skill uses the [same launcher](standalone-addons.md#local-document-conversion)
for DOCX, PPTX, XLS, XLSX and explicitly selected MarkItDown PDFs. Run it
from the owning project. Request DOCX or PPTX copies of DOC or PPT files.

### Serena installation and WSL IPv4 workaround

Codex launches the uv-managed `serena-agent` 2.1.0 through
`~/.local/bin/serena`. Its registration sets `UVX` to `~/.local/bin/uvx`
using an absolute path. Activate the intended repository and check language-server
readiness before querying symbols. [Serena lifecycle and onboarding](serena-installation-and-lifecycle.md)

Ubuntu’s active `/etc/gai.conf` gives IPv4-mapped addresses precedence 100.
This affects applications using system address selection, including Python
package downloads. Inspect the effective rules with
`grep '^precedence' /etc/gai.conf`. If downloads stall, compare IPv4 and IPv6
reachability before changing that system-wide policy. Recovery requires review
of intervening edits before restoring the prior configuration.

### Skills, hooks, and secrets

The WSL personal skill directory, `~/.agents/skills`, contains
`book-to-skill`, `change-control`, `clear-writing`, `code-registry-review`,
`codebase-memory`,
`harness-engineering`, `likec4-dsl`, `performance-review`, `playwright-cli`, and
`project-cleanup-audit`. The
[Code Registry guide](../../personal-codex-skills/docs/code-registry-review.md)
covers private exports and weekly reconciliation. The
[skill repository](https://github.com/Racerx323/personal-codex-skills) owns
their sources, evaluations, and installation procedure.

For Clear Writing on WSL, compare the installed references as well as
`SKILL.md` with the [installation manifest](https://github.com/Racerx323/personal-codex-skills/blob/main/docs/current-installation.json).
The portability test lives in `references/patterns.md`. A client can list
the skill even when that reference is out of date.

The [LikeC4 DSL skill](likec4-installation-and-configuration.md#install-the-likec4-agent-skill-globally)
uses the 1.61.1 release as its December 14 baseline. Local validation covered
all 16 model files. The independent CI pin remains 1.59.1.

For a harness audit, distinguish the local CLI from the pinned CI action.
The [template workflow](https://github.com/Racerx323/frame-and-sample/blob/main/.github/workflows/harness-score.yml)
pins v1.8.3 by commit. The [NTP workflow](https://github.com/Racerx323/homelab-ntp/blob/main/.github/workflows/harness-score.yml)
pins v1.12.3 by commit.
The December 14 personal skill uses v1.12.5 as its review baseline.
Follow its configuration checks before scanning. Compare both snapshots
with the same scanner and report reference findings separately. Keep the
workflow pins independent of the skill version.

Codex system skills live under `~/.codex/skills/.system`. Use the skill and
tool catalog supplied to the current client when selecting a capability.
Chisle and Context7 have explicit enabled entries in the Ubuntu user
configuration. The following versions are present in the Ubuntu plugin cache.
The remote marketplace inventory could not be refreshed.

| Plugin group | Locally cached versions |
| --- | --- |
| Documentation and development | Context7 1.0.2, Chisle 3.14.2, CodeRabbit 1.1.4, Codex Security 0.1.34, GitHub 0.1.13-77c10e110b37 |
| Writing and publishing | Pages 0.1.26, Sites 1.2.6-followup, Write Like Me 0.1.1, Visualize 1.0.131 |
| Other named packages | Finances 0.1.5, OpenAI Templates 0.1.1, Plugin Management 0.1.0, Work Pets 0.1.6 |

The Windows user skill directory contains `migrate-to-codex`, `openai-docs`,
`pdf`, `security-best-practices`, `security-ownership-map`, and
`security-threat-model`. Runtime discovery in the native Windows client was
outside this check.

The Proton Mail adapter runs from `~/.local/share/codex-mail/.venv`. Its
local README covers credentials and recovery. Preview the exact recipients,
subject, body, and attachments and obtain explicit approval before each send.
The adapter verifies the approved message digest at submission.

The workspace requires the managed manual helper to run through
`~/.local/share/codex-hardening/fetch-manual-private.py`. Codex Security
supplemental artifacts use persistent storage and inline content. Temporary
storage and path-based imports require a verified owner-private temporary
parent for the plugin process. Keep credential and environment values out of
inventory output. [Doppler secrets management](doppler-secrets-management.md)

## Repository validation

The applicable hooks are defined in each repository’s `.pre-commit-config.yaml`.
This repository also maintains the reusable baseline, the LikeC4 and Mermaid
jobs, and the repository governance workflow. For the checks used on a change,
consult the owning workflow and its tool pins. [Workflows](../.github/workflows)
· [GitHub Actions governance](github-actions-governance.md)

See [Code Registry MCP](code-registry-mcp.md) for the standalone Doppler helper, read-only tool list and recovery.
