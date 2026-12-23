# Code Registry in Codex

Use the hosted [MCP server](https://github.com/The-Code-Registry/mcp-server/blob/main/docs/authentication.md) for read-only scan review. The workstation needs Python 3, Doppler CLI at /usr/bin/doppler and sign-in with read access to THE_CODE_REGISTRY_MCP_TOKEN in homelab-dev/dev_personal. Keep the value in Doppler. Never print the helper output or place it in configuration, a command argument or a log.

From homelab-docs run `install -Dm700 scripts/code-registry-headers.py ~/.local/libexec/code-registry-headers`. Compare with `cmp scripts/code-registry-headers.py ~/.local/libexec/code-registry-headers`. Add this table once to ~/.codex/config.toml, preserving other entries. Adjust the absolute home path on replacement.

```toml
[mcp_servers.coderegistry]
enabled = true
url = "https://integrator.app.thecoderegistry.com/api/ai/router"
http_headers_helper = "/home/aaron/.local/libexec/code-registry-headers"
startup_timeout_sec = 30
tool_timeout_sec = 90
enabled_tools = ["list_projects", "get_project", "list_vaults", "get_vault", "get-code-vault-summary", "get-code-vault-results", "get-code-vault-reports", "get-security-issues", "get-code-smells", "get-git-history", "get-contributors", "get-components", "get-component-usage", "get-copied-code", "get-file-open-source-matches", "get-license-evidence", "get-code-iq-automated-queries", "get-the-code-score"]
```

Run `python3 -B scripts/tests/test_code_registry_headers.py` locally. Check registration with `codex mcp get coderegistry`. In a fresh Codex session confirm only the listed tools are available, list projects and match the two W-005 vaults. Stop on unexpected scope or failed authentication. Check synchronization time, scan readiness and history before comparing occurrences. Reconcile distinct IDs with each category total before claiming coverage. Use the versioned export for unresolved gaps.

Rotate through Doppler and repeat a read. To disconnect, disable this table and restart the client. Remove only the matching standalone helper when retiring the integration. Recheck the allowlist and header contract before upgrades. See the [review ledger](../../personal-codex-skills/changes/2026-12-15-code-registry-review/WORK.md).
