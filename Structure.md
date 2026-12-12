# What a T3 workspace looks like

[Start here](README.md) · [Dependencies](Dependencies.md) · [More examples](Examples.md)

A workspace gives you one place to ask for a result. The Manager coordinates the work, keeps track of decisions and returns one answer. A specialist is a defined responsibility. The Manager can perform it directly, follow a checklist or delegate it to an approved agent.

## Start small

For an occasional task, use one conversation, the setup plan and a private note with your preferences. Paste the information you want reviewed. Ask for a draft. No connected accounts, schedules or separate agents are necessary.

## Example with two optional specialists

A volunteer coordinator wants to know which shifts need people. They decide who to contact.

```text
                         You
                 request ↓ ↑ brief
                       Manager
            ┌────────────┼──────────────┐
            ↓            ↓              ↓
       Roster check   Task review    Private record
       Reads counts   Checks open    Keeps decisions,
       and freshness  follow-ups     gaps and run dates
            ↓            ↓
       Approved       Existing
       sign-up list   task list
```

The two specialists report only to the Manager. The Manager handles dependencies, reconciles disagreements and asks the user for decisions. The private record belongs to the Manager. It is not another agent or a second copy of the roster.

## Example folder layout after setup

This is an example of what the user might approve creating in a **separate private project**. The downloaded kit contains instructions and templates. Opening it does not create these folders, grant permissions or start background work.

```text
Volunteer-Planner/
├── AGENTS.md                   Shared instructions and limits
├── Manager/
│   ├── role.md                 How to coordinate and report
│   ├── roster.md               Who can handle each type of work
│   └── workflows/
│       └── weekly-coverage.md  Trigger, checks, output and recovery
├── Specialists/                Optional role instructions
│   ├── Roster-check.md
│   └── Task-review.md
└── Templates/
    └── staffing-brief.md       Blank output format

Separate access-controlled location
Private-Records/
├── decisions.md                Approved rules and exceptions
├── open-work.md                Task IDs, owners and next actions
├── run-history.md              Last verified result and failures
└── drafts/                     Private results awaiting review
```

Use existing approved tools instead of duplicating records. The paths are illustrative. Specify how the selected agent receives its instructions and verify that it can read just the intended sources. A folder name does not enforce privacy.

## Follow one request through the workspace

**You ask** “Are we covered this Saturday? Prepare a private brief. Don't contact anyone.”

| Step | Responsible role | Result |
| --- | --- | --- |
| 1. Scope | Manager | Identifies the Saturday shift and the authoritative sign-up list. Limits work to reading and drafting. |
| 2. Check coverage | Roster check | Four places required, two confirmed, one tentative. Only confirmed volunteers count toward coverage. |
| 3. Check existing work | Task review | Finds an open task to confirm the tentative volunteer. Returns its reference rather than creating a duplicate. |
| 4. Reconcile | Manager | Confirms two openings now, one if the tentative volunteer accepts. Checks the source date. |
| 5. Return a result | Manager | Presents one brief. Records the outcome only if private recordkeeping was approved. |

### What you receive

> **Saturday coverage — 2 of 4 confirmed.** Two openings remain. If the tentative volunteer confirms, one opening will remain.
>
> - [ ] Follow up on the existing confirmation task.
> - [ ] Find one additional volunteer either way.
>
> Based on the fictional Saturday sign-up list and open task V-12. No one was contacted.

If the roster cannot be read, the brief says “Coverage unknown. The current sign-up list was unavailable.” It does not report zero volunteers. If the Manager works alone, it performs the same checks sequentially and states which sources it could verify.

## Adapt it to your work

Keep the same sequence and replace the sources, checks and output. A student might use assignment dates and available study time to produce a daily checklist. A support team might use open tickets and prior replies to draft a handoff. Add a schedule only after the on-demand result is trustworthy and a person is responsible for stopping it.
