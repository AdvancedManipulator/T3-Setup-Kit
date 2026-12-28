# T3 Code · portable Manager workspace

**Extract the ZIP or copy the template files into a new, empty location.** The working project is the `Workspace` subfolder. Keep your working copy outside the shared repository. No code runs on extraction. Sign in separately on the destination.

## First session

1. Unzip locally. Keep the original setup running independently. Pick a different private folder, project name and working records for the new use case.
2. Read [Dependencies](Dependencies.md). Install or open T3 Code and sign into an approved provider on the destination. Start with one provider. No API key or paid fallback is required by these templates.
3. Register **Workspace** as a new T3 project. Start one chat named **00-Manager**. Select Plan mode for discovery if available.
4. Paste the following. Review the proposed settings before authorizing work.

> Read AGENTS.md, 00-Manager/AGENTS.md, 00-Manager/profile.md and 00-Manager/roster.md. Act as my primary Manager. This is a new use case. Ask one numbered set of questions about my goal, first deliverable, people, sources of truth, boundaries, providers, time zone and work hours. If I create or edit scripts or apps, ask whether each should have its own T3 project and persistent Manager thread. Leave that option off by default. Propose a minimal roster, an approval matrix and a sample output using fictional data. Wait for my decisions before writing anything. Keep all external actions and automation off.

5. After review, fill the profile. Copy blank tables from `00-Manager/templates/` into private `00-Manager/state/live/` without overwriting records. Enable only needed roles. The Manager should create private routing references only after each destination is confirmed.
6. Run the [acceptance checks](Workspace/00-Manager/routines/acceptance.md). Start with manual operation. A role file alone does not launch an agent, and a schedule description does not create a Windows task.

## Optional parallel work

After discovery, choose whether your Managers may [start independent work together](Workspace/00-Manager/routines/routing.md#optional-parallel-work) when it saves time. Review backlog and overnight permissions separately. The [first brief, mail scan and read-only Agents view](Workspace/00-Manager/routines/operations.md#first-brief-and-merged-reports) are optional designs. All start disabled.

## Optional script and app setup

To authorize setup once, copy the [standing instruction](Workspace/00-Manager/routines/script-and-app-projects.md#opt-in-once) into your private Manager conversation and name the scope. Your primary Manager (Head Manager) checks each tool when work starts and reuses its project and thread on later edits. Decide separately what a project Manager may report when you talk to it directly. Keep real paths and thread references in private state.

## Reference

- [Architecture and role catalog](Workspace/00-Manager/roster.md)
- [Project manager setup](Project-template/AGENTS.md)
- [Optional automation and integrations](Workspace/00-Manager/routines/operations.md)
- [Original guided setup](README.md) and [migration and recovery](Portability.md)
- [Full setup interview](T3-Implementation-Plan.md)

Replace the example defaults deliberately. Do not merge source and destination inboxes, schedules or accounts.
