# Optional operations · disabled

Use these as design examples. This bundle contains no dispatcher, mail adapters, usage collectors or live project bindings.

## One scheduler

Pick one coordinator. After explicit approval, one hidden, limited task can check every five minutes. Skip overlapping runs, set a timeout and keep a private receipt per routine and local period. Evaluate inexpensive local checks before invoking a provider. Do not start a model every tick. Report failures once, reconcile interrupted work before retry and stop if identity or source freshness is uncertain.

Example local hours are weekdays 08:00–17:00. At first activity after 08:00, summarize completed work, failures, blockers, approvals and next actions since prior close. Include the full weekend on Monday. Check calendar and mail every half hour, reminders ten minutes before events and a short wrap at 16:45. Allow only approved independent tasks overnight. During absences hold routine notices. Configure holiday and critical escalation rules with the owner.

## Inputs and outputs

- Assign authoritative sources for shared files, shared notes, private context, project register, mail, calendar, meetings and requests. Keep revision, date, source and owner. Deduplicate by task identity. Disagreements go to review.
- Daily checklist uses confirmed current work only. Show checkboxes, in-progress status and space for notes. Separate waiting, uncertain, approval, complete and weekly items. Review a digital proof before enabling any print queue.
- Preserve mail read status. Use flags for actions and categories for grouping. Infer importance from context. Draft replies only for known answers. Test on synthetic messages, then compare several approved weekdays before allowing live changes. Do not auto-send.
- Limit meetings to an approved series and confirmed replacement sessions. Review transcript access, record decisions and owners, and flag ambiguous commitments.
- A local dashboard can read private records. Keep schedule status, last success, last error and next action visible. It must not create another scheduler.

## Optional shared inbox

Keep one shared README and an approved participant directory. Each participant gets Inbox and Processed folders. Use a unique sender prefix, date and sequence. Record sender, recipient, ID, time zone, request, quantity if relevant, evidence and authorization boundary. Stage approved attachments first, verify hashes, then publish the .request.json last. Restrict access to approved paths. Reject unknown participants and duplicate IDs.

Only one recipient worker claims an item. Record .ack.json after actual notification, then .done.json after fulfillment is confirmed. A receipt does not authorize action. Require the owner to approve exact recipient, wording, quantity and attachments before forwarding a replenishment request. Purchasing requires separate authorization.
