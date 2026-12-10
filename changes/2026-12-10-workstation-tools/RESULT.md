# Workstation tooling result

Accepted for the local workstation. All five plan criteria passed.

| Criterion | Observation |
| --- | --- |
| AC-1 | Mermaid 12.2.0 selected through the shared user prefix. The tracked diagram rendered and the full pre-commit suite passed. |
| AC-2 | The active Playwright package launched Chromium 1255. The retired npx installation and both older Chromium revisions are absent. |
| AC-3 | Standalone RTK 1.3.0 and portable CBM 0.13.0 passed executable and interface checks. Ten graphs rebuilt. Parser exceptions and the client reconnection boundary are in the [ledger](WORK.md). |
| AC-4 | Both shell startup modes select the standalone binaries. Original shell files, configuration and the previous cache are available in the private maintenance backup. |
| AC-5 | Local Node 26.4.0 retired. The active NVM runtime, service, fresh MCP client and ten repositories’ hook checks passed. |
