# Optional operations · disabled

Use these as design examples. This bundle contains no dispatcher, dashboard, mail adapters, usage collectors or live project bindings.

## One scheduler

Pick one coordinator. After explicit approval, one hidden, limited task can check every five minutes. Skip overlapping runs, set a timeout and keep a private receipt per routine and local period. Evaluate inexpensive local checks before invoking a provider. Do not start a model every tick. Report failures once, reconcile interrupted work before retry and stop if identity or source freshness is uncertain.

Example local hours are weekdays 08:00–17:00. At first activity after 08:00, summarize completed work, failures, blockers, approvals and next actions since prior close. Include the full weekend on Monday. Check calendar and mail every half hour, reminders ten minutes before events and a short wrap at 16:45. Allow only approved independent tasks overnight. During absences hold routine notices. Configure holiday and critical escalation rules with the owner.

## First brief and merged reports

When enabled, start independent source checks together within the [capacity and ownership limits](routing.md#optional-parallel-work). Give each a deadline. Keep calendar reminders and the first digital brief independent of slow network checks, backups and printing. At the agreed time, present verified results promptly. Label each late, stale or failed source and the coverage still missing. Never count a failed check as an empty result.

Workers return findings to one coordinator. Only that coordinator updates shared run state and merges reports by task, source and period. Preserve distinct findings and failures. Brief the owner once, then report only material changes as late results arrive. Reconcile prior receipts before repeating any notification or other effect.

## One mail scan per run

When approved, collect eligible mail once per mailbox and review period. Share only the screened fields needed for authorized checks in a read-only, in-memory snapshot. Reuse it for the report, flags and draft candidates. Keep live mailbox objects with their owner. Discard the snapshot after the run. If coverage is partial or stale, report the gap and hold affected changes.

Merge recommendations by message before acting. Only the designated mailbox owner may apply separately approved changes or move mail. Serialize changes under one lock. Reopen the item and check its current location, manual choices, eligibility and destination immediately before each action. Skip changed or conflicting items. Verify each outcome before recording it. Analysis workers never write to the mailbox.

## Read-only Agents dashboard

If enabled, show authorized viewers the minimum needed from private [task](../templates/active-tasks.md) and [attempt](../templates/delegated-tasks.md) records. Include project, role, provider and model, host, start and elapsed time, dependencies and next owner. Distinguish queued, running, waiting, blocked, failed and verified complete. Show measured usage by window and host availability only from approved sources.

Label each source with its last observation and time zone. Mark old data stale and missing data unknown. A page refresh cannot make an old observation current. Never infer idle capacity, zero usage or success from silence. Exclude message bodies, prompts and secrets. Provide no controls to launch, retry or change work.

## Inputs and outputs

- Assign authoritative sources for shared files, shared notes, private context, project register, mail, calendar, meetings and requests. Keep revision, date, source and owner. Deduplicate by task identity. Disagreements go to review.
- Daily checklist uses confirmed current work only. Show checkboxes, in-progress status and space for notes. Separate waiting, uncertain, approval, complete and weekly items. Review a digital proof before enabling any print queue.
- Preserve mail read status. Use flags for actions and categories for grouping. Infer importance from context. Draft replies only for known answers. Test on synthetic messages, then compare several approved weekdays before allowing live changes. Do not auto-send.
- Limit meetings to an approved series and confirmed replacement sessions. Review transcript access, record decisions and owners, and flag ambiguous commitments.
- A local dashboard can read private records. Keep schedule status, last success, last error and next action visible. It must not create another scheduler.

## Optional shared inbox

Keep one shared README and an approved participant directory. Each participant gets Inbox and Processed folders. Use a unique sender prefix, date and sequence. Record sender, recipient, ID, time zone, request, quantity if relevant, evidence and authorization boundary. Stage approved attachments first, verify hashes, then publish the .request.json last. Restrict access to approved paths. Reject unknown participants and duplicate IDs.

Only one recipient worker claims an item. Record .ack.json after actual notification, then .done.json after fulfillment is confirmed. A receipt does not authorize action. Require the owner to approve exact recipient, wording, quantity and attachments before forwarding a replenishment request. Purchasing requires separate authorization.
