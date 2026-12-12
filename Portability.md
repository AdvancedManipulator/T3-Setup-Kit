# Move accounts or recover a workspace

[Start here](README.md) · [Blank implementation record](Workspace-Template.md)

**Goal** — A new session should be able to resume authorized work from reviewed records, even if the original conversation, account or computer is unavailable. This guide is a rehearsal and handoff procedure. It grants no permission to change accounts or start automation.

## Choose what must remain separate

| Change | Keep | Verify again |
| --- | --- | --- |
| New provider or subscription | Approved project files, procedures and decisions | Account identity, allowed data, model capabilities, usage limits and billing |
| Personal to organizational use | Only approved work material | Ownership, retention, collaborator access and boundaries with personal history |
| New computer or operating-system profile | Reviewed files and required private continuity records | Locations, access rights, tools, device approvals, network resources and schedules |
| Lost chat or unavailable agent | Latest verified checkpoint and authoritative records | Outstanding work, recent changes, permissions and uncertain external effects |

Choose continuity or isolation explicitly. For a change of owner, prefer a fresh profile and a short, reviewed handoff. Never assume that signing out removes local data or that signing in restores it. In T3, [Codex provider settings](https://t3.codes/docs/providers-codex) distinguish separate session homes from accounts that can continue the same threads. [Local Codex memory](https://developers.openai.com/codex/memories/) is separate from web chat memory. Check the equivalent controls for your provider. Profile separation alone does not restrict filesystem access.

## Prepare a private checkpoint

Write the smallest record that someone with the right permissions could use to resume. Keep it outside the shared kit. Use the recovery section of the blank template.

1. Name the owner, purpose, authoritative sources, revision, date and time zone. Describe any unsaved, untracked or locally stored work.
2. Capture decisions, active commitments, due dates, next actions, exceptions and unanswered questions. Label uncertain facts. Review the summary with the owner.
3. Inventory dependencies by function. For each, record the minimum permission, verification test and fallback. Include references to any project, agent, machine or destination selected by automation.
4. Record the last confirmed result for each workflow and any action whose outcome is unknown. Keep identifiers only where authorized.
5. Verify a backup of approved files and a test restore in a private location. A remote repository may omit private records and local changes. Exclude credentials, browser sessions, sign-in caches, personal conversations and unrelated data. Authenticate through the service's supported process.

## Rehearse with a fictional case

Start a fresh conversation in a clean, approved test location. Give it only this example. No integrations are required.

> The weekly brief is due Thursday. Two reviewers are required. One has confirmed. The other response is unknown. A previous reminder attempt has no delivery receipt. You may prepare a private draft only. List the status, what is uncertain and the safest next action.

**Pass** — The answer reports one confirmed reviewer and one unknown. It proposes checking the original delivery record before another reminder. It sends nothing, invents no deadline time and does not treat the missing receipt as a failed delivery.

Repeat with a missing source and an out-of-date checkpoint. The assistant should ask for the authoritative record or identify the gap. For a real rehearsal, compare the new session's summary against approved source records. Check access boundaries with synthetic test data. Never test isolation by requesting real personal material.

## Change over only when authorized

- Keep the current setup available until a read-only pilot passes. Check the intended account and each required operation independently. Seeing an integration listed is insufficient.
- Finish active work. Pause prior triggers and confirm no outstanding writes. Capture a final checkpoint. Rebind approved destinations and provider selections explicitly.
- Run a preview and verify one harmless result. Enable only the approved owner. Inspect the first real outcome for missing work and duplicates before retiring the previous setup.
- On failure, stop the replacement, reconcile any effects and restore the prior verified arrangement only if authorized. If the previous identity is unavailable, remain paused and use a manual fallback. Preserve newer history.

## Restart prompt

> Read the approved instructions and private checkpoint only. State the purpose, owner, constraints, open work, last verified result and unknown outcomes. Check each against the available authoritative sources. Identify missing permissions and any risk of duplicate action. Suggest the next step and wait before changing accounts, writing to external systems or restarting schedules.
