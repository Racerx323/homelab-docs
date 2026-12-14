# Standalone add-on result

Partial. The Ubuntu Desktop migration is complete. The WSL restart remains
open in the [ledger](WORK.md).

- AC-1 passed. A private backup covers the original controls, converter and
  client files. The Codex plugin has a separate verified copy there.
  The [launcher](../../scripts/project-markitdown) converted five formats.
  Legacy DOC and PPT were rejected, along with unsafe inputs.
- AC-2 passed. The five add-ons were disabled individually. No replacements
  were registered for Claude. Unrelated registrations were retained.
  The original standalone Codex configuration and all unrelated hooks
  matched after restart. Both Bash modes selected the standalone tools.
- AC-3 partial. Ubuntu Desktop restarted through its tray and both ports
  passed health and readiness checks. The Ubuntu distribution was not
  terminated. Permanent mode cannot be inferred from current session watches.
- AC-4. The [guide](../../docs/standalone-addons.md) links the lifecycle
  procedures and recovery checks. Validation is recorded in the ledger.

The working tree is based on `72e75664fd133266e8e18dead97ab977afc8257f`.
The installed launcher SHA-256 is
`12baa2f3c0afd89b196631dadae8ee8a87dd88a86a89491b191a99c215ec65cd`.
The managed Chisle disable removed the native plugin. Its verified
pre-change copy and original enable entry were restored before restart.

## Post-uninstall recovery

AC-2 passed again after the user uninstalled the five Desktop add-ons.
The Chisle marketplace and enable tables and plugin cache were missing.
Recovery restored all four enabled skills. The standalone tools remain
independent of Headroom. The core listeners passed health and readiness
checks after add-on download cleanup. AC-3 still awaits a WSL restart.
