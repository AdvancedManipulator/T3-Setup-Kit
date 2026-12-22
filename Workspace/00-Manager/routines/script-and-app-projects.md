# One T3 project and Manager per script or app

You can keep talking to one Head Manager. Each tool gets a project for its source and a Manager thread for its decisions, tests and unfinished work. Later fixes return to the same thread.

## Opt in once

This option is off by default. Fill in both brackets and give this instruction to your Head Manager in your private workspace.

> For [named products or source folders] in [approved T3 environment], give each standalone script or app I ask you to start or edit its own T3 project and persistent Manager thread. Check first and reuse the verified source root, project and Manager. I authorize you to register a missing project at its approved root and start a missing Manager thread. Do this only for the requested tool. Reuse them on later edits without asking again. Pause if ownership or scope is unclear. This approval covers T3 setup only and lasts until I withdraw it.

Record the scope alias and approval reference in the private [profile](../profile.md). Keep the owner's exact approval in the private [decision record](../templates/decisions.md). Existing limits on access, edits, delegation, messages, installations, deployment, schedules, shared data and Git actions still apply. Skip bulk setup.

If you also want the Head Manager informed when you speak directly to a project Manager, you can add this separate instruction.

> For these tools, answer me where I ask. Send my verified Head Manager one short update for each material decision, blocker or completed change. Include the source run, supporting evidence and next owner. Keep the conversation private. If delivery is uncertain, check for a receipt before retrying.

## Decide what gets a project

| Request | How to handle it |
| --- | --- |
| Start a standalone tool | Agree on a dedicated source folder. Create it only if authorized, then register that root. |
| Make the first change to a legacy script | Find the maintained source and identify the copy people run. Reuse the original checkout. If only an installed copy is known, pause until the owner confirms where edits belong. |
| Edit a helper, module, test or build script | Use the parent product's Manager. A tool maintained and released independently gets its own project. |
| Run a scratch command | Keep a one-time check in the current task. Apply this workflow when the command becomes a saved tool to maintain or reuse. |
| Maintain independent products in one directory | Identify each entry point, owner and file boundary. Use distinct existing product roots. If the files share one root, agree on separate project roots before setup. Never register the same folder twice, merge ownership or move files to resolve a conflict. |

## Find or create the route

1. **Look up the product.** Check the private [project routes](../templates/project-routes.md), project instructions and T3 projects and threads, including older conversations. Resolve folder aliases. Match environment, source root, entry point and owner. A title alone is insufficient. Verify project and thread identities, provider, latest run and current editor. Pause on incomplete searches, stale references or conflicting matches.
2. **Reuse first.** Restore a missing row from a verified match. Under a valid setup approval, register only a missing project and start only a missing Manager thread. Use the product name for a new project and `00-Manager · <product>` for its persistent top-level thread. Preserve existing names and instructions.
3. **Check the result.** Save each setup request reference privately as you go. If a receipt is lost, inspect the original request and current projects and threads. Recover a successful result. Retry only a confirmed missing step. Hold uncertain outcomes for review.
4. **Resume in place.** Verify the project ID and Manager thread link against the root. Keep one stable key and one route row per product in private `00-Manager/state/live/`. Verify the Head Manager return route separately. Continue in the correct thread or [hand off](routing.md) the approved task once.

On a rename or move, verify continuity, scope and the actual T3 folder. Keep the product key and Manager, update the route and record the old name or location in the private brief. A branch or working copy stays with its product. An independently maintained fork gets its own key, project and Manager when first requested. Check its approvals separately.

## A first edit from request to result

In this fictional example, the user asks the Head Manager to fix **Lantern**, a script that counts book titles. The project already exists. The Head Manager verifies the source and starts only the missing `00-Manager · Lantern` thread under the standing approval. The user has separately approved the handoff, local fix and tests.

**First message to the project Manager**

> You are Lantern's persistent project Manager. Read the project instructions. Confirm the maintained source, the version people run, the edit owner and the safe test command. Report any uncertainty before editing. Keep decisions and open work in the approved private brief.

**Work handoff**

> Change only Lantern's local reader and tests. Ignore blank lines and preserve repeated titles. Two identical titles and a blank line should count as two. An empty file should give zero. Leave the installed copy alone. Return the changed files, checks and remaining risks to the Head Manager.

**Concise outcome after verification**

> Updated Lantern's reader and tests locally. Both checks passed. The sample returned two titles and the empty file returned zero. The installed version is unchanged. Deployment awaits the release owner's decision.

The Head Manager checks the diff and test evidence, then gives the user one answer. For a direct request, the project Manager answers there. With separate reporting approval, send the Head Manager a [brief update](routing.md#direct-conversations) once per material milestone with the source run and evidence.

## Keep enough context to resume

Copy the [blank project brief](../../../Project-template/Project-Brief.md) into private working records outside Git. Link it from the route row, update it when facts change and mark unknowns explicitly.

- **Product** — purpose, owner, stable key, aliases, entry point and files it owns
- **Source and running copy** — maintained root and revision, installed location and last verified running version
- **Checks** — dependencies, build or test command, safe sample and latest evidence
- **Release** — approval references and limits, deployment owner and status, last good version and rollback procedure
- **Next step** — unfinished work, blockers, pending receipts and next owner

After a restart, compare the brief with the latest run, actual files and receipts before repeating work. For a handover, finish or pause active edits, confirm the incoming owner and permissions, then update the same route. On retirement, mark the route retired and stop assigning work. Keep history and leave files, installations and schedules alone.

## Check the workflow

Run the [fictional acceptance checks](acceptance.md#optional-script-and-app-routing) before live use. A second Lantern edit should find one project and the original Manager, require no new setup decision and leave the running copy unchanged.
