# Homelab engineering portfolio

[Start here](../.github/README.md#start-here) for new requests, resuming work and choosing priorities.

Start with the outcome. Read the owner’s next action, blockers and limits.
Check returned evidence before accepting a handoff. Continue independent
authorized work. Links assume sibling checkouts. No entry grants permission.

## Where to resume

| Question | Owner | Return condition |
| --- | --- | --- |
| Can the receiver trial resume? | [NTP W-023](../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#w-023-pilot-acceptance) | Independent recovery, W-021 and W-022 proof. Separate trial approval and attended acceptance. |
| Who detects observer loss? | [Monitoring W-021](../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/WORK.md) | Detection and escalation evidence to NTP. |
| Who owns incident alerts and fleet migration? | [Notification W-022 and W-029](../../homelab-notification/changes/2026-12-19-fleet-notification-security/WORK.md) | Authenticated receipt to Monitoring and NTP. General migration is independent. |
| Where are HA deployments tracked? | [Caddy integration](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/WORK.md) | Edge proof to Notification. [Registry](../../homelab-server-configs/Caddy/manifests/deployment-streams.tsv) owns operation state and [history](../../homelab-server-configs/Caddy/HISTORY.md) owns terminal results. |
| Who migrates clients? | [NTP W-018](../../homelab-ntp/changes/2026-12-09-source-upgrades/WORK.md) and [Nautobot W-031](../../homelab-server-configs/Nautobot/docs/ROADMAP.md#operational-follow-ups) | Return delivery or exception to Notification. |
| What needs review? | [Certificate research](../docs/ssls-wildcard-renewal-review.md) and [portfolio reconciliation](../changes/2026-12-19-engineering-portfolio/WORK.md) | Return decision, evidence and next trigger. |
| What governs practice? | [Methodology](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/WORK.md) and [change control](../../personal-codex-skills/docs/change-control.md) | Origin reviews returned evidence. |

## Dependency map

```mermaid
flowchart TD
    T[NTP receiver trial] -->|requires| S[Independent supervision]
    S -->|requires| D[Authenticated incident delivery]
    D -->|reuses| E[Caddy and Apprise endpoint]
    W[Weekly Nautobot checker] -->|first consumer| E
    F[Other fleet migration] -->|HTTP clients| E
    F -->|SMTP clients| R[Mailrise]
```

## Start work and register an owner

Use the [intake guide](../../personal-codex-skills/docs/change-control.md#start-new-work)
to classify the outcome. Check the existing owner first. Keep personal
projects local. A shared feature can have its own public-safe handoff.

1. Confirm the actual checkout root, owner, visibility, instructions,
   validation and normal recovery procedure. Check for an existing ledger
   or native roadmap. Keep private host details and receipts out of this index.
2. Under **Change records by owner**, add a level-three heading with the
   lowercase checkout slug for a dedicated fleet repository. This registers
   all its standard ledgers, including future ones. For a mixed repository
   append a space and `(selected)` to the heading. Only linked projects participate.
3. Copy a neighboring list entry for each participating ledger. Use a
   single relative Markdown link per line to `changes/<slug>/WORK.md`.
   Keep native roadmaps under **Other service entry points** for manual review.
4. Run `homelab-portfolio audit` and check status and the owner’s next
   action. The reader cannot discover omitted selected projects or new
   repositories without headings. Check membership at intake and transfer.
5. At retirement retain the historical link. Before moving or removing a
   registration, verify the successor, outstanding obligations and evidence.
   Move archival references outside the parsed section when the old checkout
   leaves the workspace. Never infer permission to delete local records.

## Keeping the index current

Add a link when a project opens. Update it on transfer or retirement.
Keep completed records discoverable. For a daily review ask Codex to
list actionable work, blockers, decisions, cleanup and dated reviews from
these owners without contacting hosts. Missing summaries do not establish
completion. Reconcile expired dates against retained evidence.

Plans own criteria. Ledgers own current work. Results own proof. Service
architecture owns design, manifests own configuration and operator guides
own installation, maintenance and recovery. When behavior changes review
affected guides, examples and installation sources. Preserve history.
Follow the [handoff procedure](../../personal-codex-skills/docs/change-control.md#independent-deliverables).

## Change records by owner

### homelab-docs

- [2026-12-10-workstation-tools](../changes/2026-12-10-workstation-tools/WORK.md)
- [2026-12-14-cbm-startup](../changes/2026-12-14-cbm-startup/WORK.md)
- [2026-12-14-standalone-addons](../changes/2026-12-14-standalone-addons/WORK.md)
- [2026-12-19-engineering-portfolio](../changes/2026-12-19-engineering-portfolio/WORK.md)

### homelab-monitoring-observability

- [2026-11-09-uptime-kuma](../../homelab-monitoring-observability/changes/2026-11-09-uptime-kuma/WORK.md)
- [2026-11-23-uptime-kuma-active-monitoring](../../homelab-monitoring-observability/changes/2026-11-23-uptime-kuma-active-monitoring/WORK.md)
- [2026-11-25-kuma-apt-updates](../../homelab-monitoring-observability/changes/2026-11-25-kuma-apt-updates/WORK.md)
- [2026-11-26-kuma-application-upgrades](../../homelab-monitoring-observability/changes/2026-11-26-kuma-application-upgrades/WORK.md)
- [2026-12-10-j2-svpi3bmf-munin](../../homelab-monitoring-observability/changes/2026-12-10-j2-svpi3bmf-munin/WORK.md)
- [2026-12-14-netdata](../../homelab-monitoring-observability/changes/2026-12-14-netdata/WORK.md)
- [2026-12-19-independent-operation-supervision](../../homelab-monitoring-observability/changes/2026-12-19-independent-operation-supervision/WORK.md)

### homelab-notification

- [2026-12-08-notification-upgrade](../../homelab-notification/changes/2026-12-08-notification-upgrade/WORK.md)
- [2026-12-19-fleet-notification-security](../../homelab-notification/changes/2026-12-19-fleet-notification-security/WORK.md)

### homelab-ntp

- [2026-12-09-source-upgrades](../../homelab-ntp/changes/2026-12-09-source-upgrades/WORK.md)
- [2026-12-13-serial-shm-trial](../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md)

### homelab-server-configs

- [2026-12-10-apache2-move](../../homelab-server-configs/changes/2026-12-10-apache2-move/WORK.md)
- [2026-12-10-caddy-cleanup](../../homelab-server-configs/changes/2026-12-10-caddy-cleanup/WORK.md)
- [2026-12-10-component-move](../../homelab-server-configs/changes/2026-12-10-component-move/WORK.md)
- [2026-12-18-jetson](../../homelab-server-configs/changes/2026-12-18-jetson/WORK.md)
- [2026-12-19-caddy-notification-integration](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/WORK.md)

### personal-codex-skills (selected)

- [2026-11-17-book-to-skill](../../personal-codex-skills/changes/2026-11-17-book-to-skill/WORK.md)
- [2026-11-27-project-cleanup-audit](../../personal-codex-skills/changes/2026-11-27-project-cleanup-audit/WORK.md)
- [2026-12-14-codebase-memory](../../personal-codex-skills/changes/2026-12-14-codebase-memory/WORK.md)
- [2026-12-14-harness-engineering](../../personal-codex-skills/changes/2026-12-14-harness-engineering/WORK.md)
- [2026-12-14-likec4-dsl](../../personal-codex-skills/changes/2026-12-14-likec4-dsl/WORK.md)
- [2026-12-14-playwright-cli](../../personal-codex-skills/changes/2026-12-14-playwright-cli/WORK.md)
- [2026-12-15-code-registry-review](../../personal-codex-skills/changes/2026-12-15-code-registry-review/WORK.md)
- [2026-12-15-engineering-methodology](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/WORK.md)

## Other service entry points

- [NTP readiness](../../homelab-ntp/ntpsec/docs/PRODUCTION-READINESS.md)
- [Webmin observations](../../homelab-server-configs/Webmin/docs/DISK_DISCOVERY_OBSERVATION_STATUS.md)
- [DNS](../../homelab-dns/AGENTS.md), [network](../../homelab-network/AGENTS.md) and [scripts](../../homelab-scripts/AGENTS.md) use local instructions.
- Workstation recovery stays in the private configuration repository.

## Daily review

Run [homelab-portfolio](../scripts/homelab-portfolio) from a sibling
checkout layout. Python 3.10 or later is sufficient. From this repository
invoke `scripts/homelab-portfolio status`. To use the short command on a
replacement workstation, link this script into an unused
`~/.local/bin/homelab-portfolio` on PATH.

| Command | What to review |
| --- | --- |
| `homelab-portfolio status` | Project status and reconciliation date |
| `homelab-portfolio next` | Owner steps on open and in-progress projects |
| `homelab-portfolio blocked` | Blockers including partial holds |
| `homelab-portfolio overdue` | Pending dates before today in the workstation time zone |
| `homelab-portfolio decisions` | Decisions awaiting an owner |
| `homelab-portfolio audit` | Index drift, duplicate IDs, invalid summaries and legacy paths |

Append `--json` for version 1 structured output including source paths. Check the
exit status and errors before using partial results. Invalid entries or
index drift return 1. Legacy records are visible but excluded from the
automated views. Review native service records separately, especially
[Nautobot](../../homelab-server-configs/Nautobot/docs/ROADMAP.md).
No report grants permission, schedules a check or contacts a host.

Use the [conversion guide](../../personal-codex-skills/docs/engineering-ledger.md)
on resume. Run the [risk-based review](documentation-review.md) when
operating facts change. Run `python3 -B scripts/tests/test_portfolio.py`
after changing the reader.
