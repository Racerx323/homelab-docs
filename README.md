# Start here

Open Codex in the project checkout or the parent workspace. Describe the
outcome you want. If you know the project or task, name it. Codex can
find the owner and choose the appropriate records.

[Find an existing project](portfolio/README.md#where-to-resume) ·
[Start new work](#start-new-work) ·
[Choose what to do next](#choose-what-to-do-next)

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
[documentation review](portfolio/documentation-review.md). Check the
[owning ledger](changes/2026-12-19-engineering-portfolio/WORK.md#next-action)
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
| New fleet capability | [Register its owner](portfolio/README.md#start-work-and-register-an-owner) and define acceptance |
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

Use the [daily review guide](portfolio/README.md#daily-review) for setup,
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
