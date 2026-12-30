# Documentation review queue

[W-011](../changes/2026-12-19-engineering-portfolio/WORK.md) tracks this
activity. Work in risk order within each service. Continue independent
changes. Do not require a fleet audit before unrelated deployments.

| Priority | Docs and responsible owner | Evidence that closes the review |
| --- | --- | --- |
| 1 | Service owners, deployment, recovery and security | Trace current approval, failure branch and stop condition to maintained executable behavior. Start with Caddy, Notification and NTP. |
| 2 | Installer owners, replacement and provisioning | Trace prerequisites and accepted corrections through inventory, installation and recovery without historical bundles. |
| 3 | Project owners, active work and acceptance | Compare deadlines, handoffs and status with actual receipts. Keep missing proof open. |
| 4 | Architecture owners, inventory and dependencies | Compare diagrams and trust boundaries with maintained manifests and service owners. |
| 5 | Maintainers, troubleshooting and examples | Check commands, expected results and links against maintained interfaces without contacting targets. |
| 6 | Record owners, archived documents | Confirm navigation identifies superseding guidance. Preserve original evidence and approvals. |

## Next review

Docs and Webmin should trace fresh installation from current inputs
through the startup guard without the [retired credentials](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#wildcard-retirement-complete).
Reuse the [six local recovery checks and first installation regression](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-29-managed-renewal).
Return any missing installation steps to Webmin. Verify the controller
with the operator at the next authorized renewal.

## Review loop

```mermaid
flowchart TD
    A[Select service and highest risk] --> B[Compare guide with authoritative source]
    B --> C{Enough evidence?}
    C -->|No| D[Record gap and owner]
    C -->|Yes| E{Guidance current?}
    E -->|Yes| F[Link proof in service record]
    E -->|No| G[Correct guide or point to successor]
    G --> H[Verify text and diagram against source]
    H --> F
```

Start with the service’s current entrypoint. Audit the operator decision,
its underlying source and the smallest confirming check. If evidence is
missing, stop that conclusion and assign the gap. Record scope, revision,
decision and links in the owning ledger. Return evidence to W-011. Close
only after all six areas have dispositions or explicit scoped deferrals.

## Review inherited requirements

For W-011, use the [decision flow](../../personal-codex-skills/docs/engineering-methodology.md#decide-whether-a-concern-should-stop-work)
when tracing instructions to implementation. Compare the phase and consequence
with the original rule. Return findings to the owner and distinguish actual
blockers from later checks. The [W-035 review](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/RESULT.md#ac-016-decision-review)
covers the reported incidents. Continue the wider review independently.

## First review

December 19. The shared sender guide now delegates status to its ledger.
Netdata enrollment and the Nautobot pilot have separate evidence reviews.
The NTP retry remains held. These samples do not establish fleet coverage.
The first review compared the [Caddy onboarding procedure](../../homelab-server-configs/Caddy/docs/APPLICATION_ONBOARDING.md)
and the [deployment lifecycle](../../homelab-server-configs/Caddy/docs/DEPLOYMENT_LIFECYCLE.md)
with the [operation specification](../../homelab-server-configs/Caddy/manifests/serving-health-operation.yaml)
at server revision b2d35ff. Primary checks before replication and restoration
before exposure agree. Partial replication requires reconciliation and
continued DNS hold. No Caddy deployment test.

December 22. Notification's [sidecar installation](../../homelab-notification/apprise-api/docs/CONFIGURATION.md) now retains the locally built image by tag while the service selects the immutable ID. Verify permissions and policy before changing the locked drop-in. Restore the recorded predecessor on failed activation. W-026 verified automatic startup on the second reboot. W-034 retains both listener decisions.

For NTP compare the [source upgrade record](../../homelab-ntp/changes/2026-12-09-source-upgrades/WORK.md) with [native recovery](../../homelab-ntp/ntpsec/operations/source-upgrade/native.py). Preserve candidate identity and recovery receipts. The [weekly checker](../../homelab-ntp/ntpsec/operations/source-upgrade/release_check.py) now uses verified HTTPS in source. Keep W-018 open for production pairing and acceptance. Installed transport remains unchanged. [W-020 closed December 24](../../homelab-ntp/changes/2026-12-09-source-upgrades/RESULT.md#w-020-december-24-disposition) with four missing originals. Reopen only if new evidence surfaces. No NTP deployment or replay. Next trace replacement installation from declared inputs.
