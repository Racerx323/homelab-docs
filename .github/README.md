# Homelab documentation

[Continue work](#continue-work) · [Start new work](#start-new-work) ·
[Choose a priority](#choose-what-to-do-next) · [Find a service](#service-and-repository-map) ·
[Development tools](#development-tools)

This repository connects the [engineering portfolio](../portfolio/README.md),
the [architecture model](../architecture/likec4/README.md) and the
[workstation guides](../docs/development-tool-stack.md). Service owners
maintain their own installation, recovery and acceptance records.

## Start here

Open Codex in the project checkout or the parent workspace. Describe the
outcome you want. If you know the project or task, name it. Codex can
find the owner and choose the appropriate records.

```mermaid
flowchart TD
    A[What do you want to do?] --> B[Continue work]
    A --> C[Start something new]
    A --> D[Choose a priority]
    D --> E[Review available work and decisions]
    E --> B
    B --> F[Check the owning record and evidence]
    C --> G{Existing work covers it?}
    G -->|Yes| F
    G -->|No| H[Classify the request and choose an owner]
    F --> I{Next step clear and authorized?}
    H --> I
    I -->|Yes| J[Proceed within scope and verify]
    I -->|No| K[Hold that step and identify the missing decision]
```

## Continue work

> Resume **[project and task ID]**. Check the latest evidence, open
> obligations and approval limits. Tell me what changed since the last
> handoff and proceed with the next authorized step.

Include the project name because task IDs repeat. For example, use
**Homelab Docs portfolio W-011** to resume the
[documentation review](../portfolio/documentation-review.md). Check the
[owning ledger](../changes/2026-12-19-engineering-portfolio/WORK.md#next-action)
for the current step.

Read **Current position**, **Next action** and any standing limits in the
owner’s work ledger. Use the plan for acceptance criteria and the result
for evidence. If records disagree, reconcile the affected step first.
A previous approval may have expired or been consumed.

## Start new work

> I want to **[outcome]**. I’ll consider it complete when **[observable
> result]**. Please check for related work first. **[Optional limits, such
> as planning only or local changes only.]**

| Request | Where it goes |
| --- | --- |
| Question or assessment | Get an answer or recommendations in chat |
| Standalone routine fix | Make and verify the scoped change directly |
| Work already underway | Reuse the owner’s ledger, even for a small fix |
| Substantial personal project | Keep the plan, work and results in its own repository |
| New fleet capability | [Register its owner](../portfolio/README.md#start-work-and-register-an-owner) and define acceptance |
| Personal project using a shared service | Register only the shared deliverable and return evidence privately |

If you only know the goal, start with that. You can ask for a plan before
implementation. Codex should ask when a decision changes scope, risk,
acceptance or authority.

## Choose what to do next

> Review my homelab portfolio without contacting hosts. Show actionable
> work, blockers, overdue reviews and decisions I own. Include independent
> work that can proceed. Recommend one next step and link its owner.

For a terminal review, run these from the Homelab Docs checkout.

```bash
scripts/homelab-portfolio next
scripts/homelab-portfolio decisions
scripts/homelab-portfolio overdue
scripts/homelab-portfolio blocked
```

Use the [daily review guide](../portfolio/README.md#daily-review) for setup,
status and audit commands. Check legacy ledgers and native roadmaps
separately. An empty report cannot establish that all work is complete.

## Leave a reliable handoff

> Reconcile the work before we pause. Record what passed, what remains
> uncertain, who owns each open item and the next step or review trigger.
> Update affected guides and keep raw evidence private.

For cancellation or retirement, identify remaining cleanup and recovery
duties. Keep holds in place until their conditions are satisfied. Request
live operations, notification delivery, destructive cleanup or publication
explicitly when you intend them.

## Service and repository map

Use the [network topology](https://github.com/Racerx323/homelab-network#topology)
for physical connections and VLANs. Use the [LikeC4 model](../architecture/likec4/README.md)
for relationships across services. For current rollout decisions, check
the [owner’s ledger](../portfolio/README.md#where-to-resume).

| Where to look | What it covers |
| --- | --- |
| [Homelab Docs](../portfolio/README.md) | Project discovery, dependencies, [documentation reviews](../portfolio/documentation-review.md) and [change records](../changes/) |
| [Network](https://github.com/Racerx323/homelab-network) | UniFi gateway, switching, wireless, network segmentation, address management and LoRaWAN |
| [DNS](https://github.com/Racerx323/homelab-dns) | Pi-hole filtering, Unbound resolution, synchronization and diagnostics |
| [Server configurations](https://github.com/Racerx323/homelab-server-configs) | Foundation provisioning, Caddy and Keepalived, Nautobot, Apache, Webmin, host storage and recovery |
| [Time services](https://github.com/Racerx323/homelab-ntp) | NTPsec and GPSD installation, receiver trials, client configuration and upgrade verification |
| [Notifications](https://github.com/Racerx323/homelab-notification) | Apprise API, Mailrise SMTP relay, Podman services and [sender onboarding](https://github.com/Racerx323/homelab-notification/blob/main/apprise-api/docs/FLEET_SENDERS.md) |
| [Monitoring](https://github.com/Racerx323/homelab-monitoring-observability) | Munin, Uptime Kuma, Netdata and independent operation supervision |
| [Administration scripts](https://github.com/Racerx323/homelab-scripts) | Windows, Linux and WSL utilities and automation |

## Development tools

Start with the [development tool stack](../docs/development-tool-stack.md)
for supported versions and installation channels. Follow the setup guides
for [Mermaid](../docs/mermaid-installation-and-configuration.md),
[LikeC4](../docs/likec4-installation-and-configuration.md) and
[Doppler](../docs/doppler-secrets-management.md).

Install the Git hook once per checkout. Run the local checks from the
repository root before submitting changes.

```bash
pre-commit install
pre-commit run --all-files
likec4 validate --json --no-layout architecture/likec4
```

> [!WARNING]
> The optional [Erode review](../docs/erode-installation-and-configuration.md)
> sends staged changes and architecture context to the configured AI
> provider and may consume quota. Run the manual hook only with approval
> for that disclosure.

See [contribution guidance](CONTRIBUTING.md), [issue templates](ISSUE_TEMPLATE/),
[security reporting](SECURITY.md) and the [GPL v3 license](../LICENSE.md).
