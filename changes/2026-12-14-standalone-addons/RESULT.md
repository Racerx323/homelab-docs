# Standalone add-on result

Accepted December 22. Earlier partial results follow for context.

- AC-1 passed. A private backup covers the original controls, converter and
  client files. The Codex plugin has a separate verified copy there.
  The [launcher](../../scripts/project-markitdown) converted five formats.
  Legacy DOC and PPT were rejected, along with unsafe inputs.
- AC-2 passed. The five add-ons were disabled individually. No replacements
  were registered for Claude. Unrelated registrations were retained.
  The original standalone Codex configuration and all unrelated hooks
  matched after restart. Both Bash modes selected the standalone tools.
- AC-3 before restart. Ubuntu Desktop restarted through its tray and both ports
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
checks after add-on download cleanup. The [December 22 startup](#december-22-startup) completed AC-3.

## December 22 startup

AC-3 passed. WSL began a new boot at 09:44 CST. The enabled user service started a permanent daemon. The boot journal recorded ten Git scans and ten verified registrations with zero failures by 09:45:15. Native status later showed permanent mode with zero committed clients. No forced disconnect or restart.
Both Headroom ports returned 200 for health and readiness. Both interactive shell modes resolved all four standalone commands under the user bin directory. Desktop retained only core downloads, its ownership ledger was empty and Codex retained the standalone Serena and CBM commands, one RTK hook and all four Chisle skills.
