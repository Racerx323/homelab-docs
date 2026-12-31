# Homelab engineering portfolio

[Start here](../.github/README.md#start-here) for new requests, resuming work and choosing priorities.

Start with the outcome. Read the owner’s next action, blockers and limits.
Check returned evidence before accepting a handoff. Continue independent
authorized work. Links assume sibling checkouts. No entry grants permission.

## Where to resume

[December 30 review](../changes/2026-12-19-engineering-portfolio/RESULT.md#december-30-evening-review) and
[December 29 operating decisions](../changes/2026-12-19-engineering-portfolio/RESULT.md#december-29-operating-decisions).
Aaron should check [Registry account access and charged volume](../../personal-codex-skills/changes/2026-12-15-code-registry-review/WORK.md#next-action)
now. Review [managed renewal evidence](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-29-managed-renewal) separately from access acceptance.

[Weekly sender DNS passed](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#weekly-dns-acceptance). [Caddy W-062 archived and replacement verified](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#w-062-archive-and-replacement). [W-030 deployed on both proxies and svmf](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#revision-3-live-results). Four tests confirmed. [W-030 archive verified](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#w-030-terminal-publication). Aaron accepted the Caddy outage-test exception. [Weekly delivery and backend startup passed](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-22-weekly-acceptance). [Pi-hole cold return passed](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-22-cold-return). Preserve listener holds. Check [legacy dependencies](../changes/2026-12-19-engineering-portfolio/RESULT.md#legacy-impact-review) before changing alert routes.

| Question | Owner | Return condition |
| --- | --- | --- |
| Will Code Registry stay within capacity? | [W-013 and W-005](../../personal-codex-skills/changes/2026-12-15-code-registry-review/WORK.md#next-action) | [Measured volume exceeds capacity](../../personal-codex-skills/changes/2026-12-15-code-registry-review/RESULT.md#capacity-reduction-review). Verify continuity and category coverage. |
| What passed before the Nautobot upgrade? | [Nautobot W-033](../../homelab-server-configs/Nautobot/docs/ROADMAP.md#current-next-action) | December 25 local scheduled checks passed. Independent snapshot matched. Eight baseline trees matched. No changes observed in 68 older trees during the cycle. December 2 disposal verified. Failure receipts retained. Historical gaps limit retrospective claims only. |
| Is the serving Nautobot release protected? | [Nautobot W-042](../../homelab-server-configs/Nautobot/docs/ROADMAP.md#december-30-production-upgrade) | 3.3.2 is serving. Verify the scheduled backup and freshness on December 31 at 07:15 CST, then qualify isolated restoration separately. Retain the checkpoint. Replacement requires the matching annotated release archive. |
| Where does inventory migration resume? | [Nautobot W-006](../../homelab-server-configs/Nautobot/docs/ROADMAP.md#first-authority-transfer) | Select the first membership consumer. Keep Git authoritative pending Aaron’s approval. |
| Why did ntpviz miss the December 24 collection? | [Monitoring W-045 incident context](../../homelab-monitoring-observability/changes/2026-12-20-munin-contact-assurance/RESULT.md#december-24-switch-maintenance) | Switch maintenance interrupted Ethernet during collection. Publication recovered at 09:03 CST. No network repair remains. |
| Which integrations are required? | [Netdata W-060](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-25-integration-coverage) | Review hardware and software before installation. All five reviewed. [Both resolvers verified](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#w-060-rollout). |
| Why did .50 have fewer alerts? | [Notification W-039](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-25-replacement-alert-gap) | [W-047 activated](../../homelab-monitoring-observability/changes/2026-12-20-munin-contact-assurance/RESULT.md#w-047-master-activation). Both polls passed. [Both .50 alerts confirmed on all three destinations](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-039-confirmed-delivery). |
| Did the preferred proxy reconnect? | [Netdata W-058](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-30-dispatcher-installation) | Both dispatchers installed and standby route restored. Verify the next natural link activation on each proxy and recheck preferred backfill December 31. |
| Can Netdata expand? | [Netdata W-053](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-24-pilot-disposition) | Aaron accepted the measured pilot with limits. Expansion provisionally approved. [AC-013 recovery passed](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#ac-013-recovery). [Five Agents run 2.13.1](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-24-agent-upgrade). Nine containers report. [W-057 and W-058](../../homelab-monitoring-observability/netdata/workloads/README.md) cover Podman and Caddy. [Persistent sources installed](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-24-persistent-source-policy). [Proxy enrollment and HA passed](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-24-proxy-acceptance). Split the December 31 memory review at the [Parent restart](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-25-parent-rotation). |
| How are held Netdata Agents updated? | [Netdata W-059](../../homelab-monitoring-observability/changes/2026-12-14-netdata/WORK.md#w-059-held-agent-updates) | [Weekly timer restored, test received](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-24-held-release-and-health-checks). [First weekly run passed](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-28-follow-up). Recheck [mixed candidates](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#december-29-interim-memory-and-patch-review) before qualification. Keep upgrades attended. The weekly check covers all five Agents. |
| Is the Kuma weekly checker authenticated? | [Notification W-035](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-035-checker-activation) | Paired route, receipt and timer recovery verified. [Both scheduled runs passed](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-28-follow-up). [W-036 dashboard alerts migrated](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-24-client-cutover). |
| Where is the .51 trial? | [NTP W-008B](../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#w-008b-early-recovery) | A Jetson probe timed out and automatic zero restoration ran. No corrected day qualified. [Keep zero pending a concrete fallback need](../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#december-29-test-reassessment). Do not replay. |
| Can the receiver trial resume? | [NTP W-023](../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#w-023-pilot-acceptance) | W-022 delivery passed. W-021 still needs production coverage and independent recovery before solo operation. Keep the trial paused. [W-008B](../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md#w-008b-early-recovery) was a separate .51 measurement. Its approval excludes W-023. |
| Could a missed failure during unattended work matter? | [Monitoring W-021 reuse review](../../homelab-monitoring-observability/supervision/README.md#reuse-decision) | During planning, record whether existing safeguards suffice, W-021 fills a specific gap or work must stay attended or deferred. Verify coverage before exposure. |
| Can Android and browser clients migrate? | [Notification W-045](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-30-browser-origin) | Corrected public Host passed isolated checks. Confirm VPN source exclusion. Check browser state and Android management without a separate login. Verify VLAN 1 boundaries, both proxy accounts and existing senders before DNS publication and phone acceptance. |
| Who owns incident alerts and fleet migration? | [Notification W-022 and W-029](../../homelab-notification/changes/2026-12-19-fleet-notification-security/WORK.md) | Authenticated receipt to Monitoring and NTP. [Consumer review](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-24-sender-reconciliation) continues. [W-067 activated both proxies](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#w-067-fleet-activation). [Windows ACL and sender credentials verified](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#windows-hardening-and-credential-custody). [Windows and Pi 4 receipts confirmed](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-25-listener-and-receipt-review). Qualify full [Android HTTPS management on VLAN 1](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-045-default-lan). Keep both listeners. |
| Can a failed notification safely be retried? | [Notification W-044](../../homelab-notification/changes/2026-12-19-fleet-notification-security/WORK.md#contact-evidence) | Return per-destination evidence and recovery decisions to W-036 through W-039. |
| Can Munin detect contact loss and recover after a rebuild? | [Monitoring W-045 and W-046](../../homelab-monitoring-observability/changes/2026-12-20-munin-contact-assurance/WORK.md) | W-045 passed. Aaron confirmed email and Pushover alongside Discord. W-046 passed isolated rebuild and recovery. W-039 retains transport review. |
| What remains after Pi-hole mail enrollment? | [Notification W-040](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-040-preferred-deployment) | Both hosts passed controlled routing. [Scheduled launches verified](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-22-scheduled-review). [Four natural Webmin reports verified](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-29-natural-package-reports). [Foundation W-005](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/WORK.md#mail-frontend-convergence) owns package-managed sendmail on both hosts. [W-016](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#w-016-attended-release) deployed the five-second check on both nodes. [W-011 failover accepted](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#w-011-failover-acceptance). Caddy to check login readiness at the next approved preferred reboot. Check the next report-producing event after package installation. |
| Why did the Pi 4 SMART pilot still notify? | [Notification W-041](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-041-pilot-mail-retirement) | Retired the affected drive’s SelfTest mail on December 21. Monitoring and other warning routes remain enabled. Recheck at hook upgrade or drive replacement. |
| What caused the recurring 05:30 rejection? | [Notification W-034](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-034-guarded-pi-4-schedule) | [Pi 4 and Windows reviews](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-25-scheduled-reviews) passed local and Discord checks. [Aaron confirmed both other destinations](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-25-listener-and-receipt-review). Historical attribution remains probable. Preserve both listeners. |
| Where do I resume Webmin HTTPS onboarding? | [Pi-hole Foundation W-010, W-012, W-014 and W-015](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/WORK.md#tasks-and-findings) | Review the [fleet qualification results](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#fleet-webmin-qualification). Use the [recovery review](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-25-production-recovery). [All six use HTTPS](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-25-first-webmin-wildcard-installations). [Mapping and listener gone](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-28-follow-up). [SVMF isolation verified](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#december-29-svmf-webmin-isolation). [VLAN 200 policy verified](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-29-gateway-review). [.51 hold released](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-29-webmin-release). |
| Did an alert reach Discord? | [Notification W-043](../../homelab-notification/changes/2026-12-19-fleet-notification-security/RESULT.md#w-043-discord-evidence) | W-043 verified [channel history](../../homelab-notification/discord/README.md) and returned four Kuma matches to W-036. Human receipt remains separate. |
| Can Codex review retained Netdata charts without repeated sign-in? | [Netdata W-054](../../homelab-monitoring-observability/changes/2026-12-14-netdata/WORK.md#w-054-codex-access-to-the-netdata-parent) | [W-055 qualified](../../homelab-monitoring-observability/changes/2026-12-14-netdata/RESULT.md#w-055-netdata-cloud-mcp-pilot). Use Cloud MCP first and retain browser fallback. W-053 was accepted with documented limits. See [MCP discovery](../docs/development-tool-stack.md#mcp-discovery) for session checks. |
| What remains for local Caddy validation? | [Caddy W-057](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/WORK.md#w-057-debian-validation) | The [isolated certificate test](../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/RESULT.md#certificate-path-reassessment) used an extra container capability. Both suites still need a compatible disposable Debian runtime under W-057 restrictions. |
| Can the shell mask a deployment result? | [Methodology W-058](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/WORK.md#tasks-and-findings) | P1 assessed. Apply the [verified shell procedure](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/RESULT.md#launch-and-reconciliation) before reuse. Never retry on session status alone. |
| Why does Keepalived validation return 143 repeatedly? | [Caddy W-068](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#w-068-recurring-keepalived-parser-check) | [W-068 resolved](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/RESULT.md#december-25-ha-preflight). Use shared HA preflight without the production parser. |
| How can we simplify Caddy deployment? | [Modernization W-016 and W-017](../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/WORK.md#next-action) | [Both orders passed in isolation](../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/RESULT.md#w-016-order-verification). Verify external inputs and native recovery before retiring selectors. [Registry W-013](../../personal-codex-skills/changes/2026-12-15-code-registry-review/WORK.md#next-action) owns measured savings. |
| Where are HA deployments tracked? | [Caddy integration](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/WORK.md) | Edge proof to Notification. [Candidates](../../homelab-server-configs/Caddy/manifests/deployment-candidates.tsv) can prepare independently. [Registry](../../homelab-server-configs/Caddy/manifests/deployment-streams.tsv) owns operation state and [history](../../homelab-server-configs/Caddy/HISTORY.md) owns terminal results. |
| Who migrates clients? | [NTP W-018](../../homelab-ntp/changes/2026-12-09-source-upgrades/WORK.md) and [Nautobot W-031](../../homelab-server-configs/Nautobot/docs/ROADMAP.md#operational-follow-ups) | [Caddy W-069](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/WORK.md#next-action) accepted both NTP routes on both proxies and the VIP. The [.51 HTTPS test](../../homelab-ntp/changes/2026-12-09-source-upgrades/RESULT.md#december-30-https-cutover) passed. Review the first scheduled run January 4. Keep .50 held pending .51 acceptance and separate approval. |
| What needs review? | [W-025 certificate automation review](../docs/ssls-wildcard-renewal-review.md#w-025-disposition) and [portfolio reconciliation](../changes/2026-12-19-engineering-portfolio/WORK.md) | Use the [fleet renewal inventory](../docs/ssls-wildcard-renewal-review.md#fleet-renewal-inventory) including Apache, Netdata and Apprise. [All eleven migrated and retirement verified](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#wildcard-retirement-complete). Both W-024 checks passed. [Webmin recovery passed locally](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/RESULT.md#december-29-managed-renewal). Verify the controller at the next authorized attended renewal. ACME remains on watch. |
| How do findings reach the portfolio? | [Methodology W-047](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/RESULT.md#w-047-finding-reconciliation-gap) | Check [findings against owner records](#follow-findings-to-their-owners) before handoff. |
| How do I resume workflow simplification? | [Methodology AC-029](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/RESULT.md#ac-029-workflow-simplification) | Check [remaining work](../../personal-codex-skills/changes/2026-12-15-engineering-methodology/WORK.md#tasks-and-findings) and follow [change control](../../personal-codex-skills/docs/change-control.md). |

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

## Follow findings to their owners

Before handing off a tracked assessment, compare its findings, failed
checks and corrections with the [owning tasks](../../personal-codex-skills/skills/change-control/SKILL.md#reconcile-findings-before-handoff).
Check priority, owner, impact, next check and closure evidence. Link
shared findings to one decision and retain each service’s obligations.
For example, W-044 covers delivery uncertainty while W-045 and W-046
require independent proof of contact detection and rebuild safety.

Run `homelab-portfolio audit`, then check `status` and the relevant
`next`, `blocked`, `decisions` or review view. Follow the index link to
each owner and locate the actual ID and return path. A valid summary
can still omit a finding. Keep secondary tasks in the owning ledger.
Fix omissions within scope or report them explicitly. Registration
does not authorize execution.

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
- [2026-12-20-munin-contact-assurance](../../homelab-monitoring-observability/changes/2026-12-20-munin-contact-assurance/WORK.md)

### homelab-notification

- [2026-12-08-notification-upgrade](../../homelab-notification/changes/2026-12-08-notification-upgrade/WORK.md)
- [2026-12-19-fleet-notification-security](../../homelab-notification/changes/2026-12-19-fleet-notification-security/WORK.md)

### homelab-ntp

- [2026-12-09-source-upgrades](../../homelab-ntp/changes/2026-12-09-source-upgrades/WORK.md)
- [2026-12-13-serial-shm-trial](../../homelab-ntp/changes/2026-12-13-serial-shm-trial/WORK.md)

### homelab-server-configs

- [Nautobot](../../homelab-server-configs/Nautobot/docs/ROADMAP.md)
- [2026-12-10-apache2-move](../../homelab-server-configs/changes/2026-12-10-apache2-move/WORK.md)
- [2026-12-10-caddy-cleanup](../../homelab-server-configs/changes/2026-12-10-caddy-cleanup/WORK.md)
- [2026-12-10-component-move](../../homelab-server-configs/changes/2026-12-10-component-move/WORK.md)
- [2026-12-18-jetson](../../homelab-server-configs/changes/2026-12-18-jetson/WORK.md)
- [2026-12-19-caddy-notification-integration](../../homelab-server-configs/changes/2026-12-19-caddy-notification-integration/WORK.md)
- [2026-12-19-caddy-workflow-modernization](../../homelab-server-configs/changes/2026-12-19-caddy-workflow-modernization/WORK.md)
- [2026-12-20-pihole-foundation](../../homelab-server-configs/changes/2026-12-20-pihole-foundation/WORK.md)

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

- [Timekeeping](../../homelab-ntp/ntpsec/docs/OPERATIONS.md), [DNS](../../homelab-dns/.github/README.md) and [network](../../homelab-network/.github/README.md)
- [Webmin](../../homelab-server-configs/Webmin/docs/OPERATIONS.md), [Nautobot](../../homelab-server-configs/Nautobot/docs/ROADMAP.md), [Caddy](../../homelab-server-configs/Caddy/README.md) and [other server services](../../homelab-server-configs/.github/README.md)
- [Monitoring](../../homelab-monitoring-observability/README.md), [notifications](../../homelab-notification/.github/README.md) and [shared scripts](../../homelab-scripts/.github/README.md)
- Workstation recovery stays in the private configuration repository.

## Daily review

Compare the answers above with the owning results before handing off.
Follow the [portfolio repair procedure](../../personal-codex-skills/skills/change-control/SKILL.md#repair-the-engineering-portfolio-during-review).
Report corrected records and any remaining uncertainty.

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
| `homelab-portfolio overdue` | Prior due dates and timed reviews at or past their Chicago resume minute |
| `homelab-portfolio upcoming` | Future resume times and date-only entries from today onward, including later reviews of overdue work |
| `homelab-portfolio attendance` | Intervention and expiring observation windows |
| `homelab-portfolio reminders` | Missing, manual or failed reminders |
| `homelab-portfolio retention` | Deadlines within seven days, past deadlines and unknown limits |
| `homelab-portfolio decisions` | Decisions awaiting an owner |
| `homelab-portfolio audit` | Index drift, duplicate IDs, invalid summaries and legacy paths |

Append `--json` for version 1 structured output including source paths. Check the
exit status and errors before using partial results. Invalid entries, missing summaries and
index drift return 1. Reconcile each unclassified ledger and
record a disposition before relying on the automated views.
The Nautobot roadmap supplies a full project summary, including rotation.
The time-based views also include the native NTP readiness reviews. Date-only records appear as unclassified until
the owner reconciles them. Verified means the owner checked the saved
occurrence. Reports do not query Apprise, establish receipt or wake Codex.
Use the [check-in policy](../../personal-codex-skills/templates/engineering-methodology.md#scheduled-check-ins-and-reminder-lifecycle).
No report grants permission, schedules a check or contacts a host.

Use the [conversion guide](../../personal-codex-skills/docs/engineering-ledger.md)
on resume. Run the [risk-based review](documentation-review.md) when
operating facts change. Run `python3 -B scripts/tests/test_portfolio.py`
after changing the reader.
