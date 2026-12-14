# Three fictional starting points

Use these to see how the same planning process changes with the work. None requires a specific service. The examples grant no permissions.

## Individual · Study planning

**Request** “Turn the assignments I paste here into a study plan. I have 40 minutes tonight. Don't connect my calendar.”

**Input** A reading due tomorrow takes 25 minutes. A practice quiz takes 15 minutes. The quiz has no stated deadline.

**Preview**

- [ ] Read the assigned chapter — 25 minutes, due tomorrow.
- [ ] Complete the practice quiz — 15 minutes, deadline unknown.
- Total — 40 minutes. No calendar changes.

**Setup** One reusable chat prompt. No specialist, saved state or schedule. If the reading takes longer, ask which item to move. Never invent a deadline.

## Small team · Event coordination

**Request** “Each week, turn approved sign-up counts into a private staffing brief. I decide who to contact.”

**Input** Saturday needs four volunteers. Two are confirmed, one is tentative. The latest sign-up list is available.

**Preview** “Saturday needs two more confirmed volunteers. If the tentative volunteer confirms, one opening remains. Coordinator to review before outreach.”

**Setup** One coordinator and a read-only source. Store only aggregate counts in the brief. Ask about week boundaries and the delivery destination. On a missing list, report unknown coverage. On a second run for the same event, update the preview without duplicate outreach. If scheduling is unavailable, use a weekly manual request.

### Delegation-first example

The user opts in for read-only staffing checks. The following handoff and history are fictional.

**Progress update** “Roster Check is using Provider A to verify Saturday's counts. I'll compare the result with the latest sign-up list before preparing your brief.”

| ID / attempt | Date | Assignment | Specialist / provider | Outcome and evidence | Measured usage |
| --- | --- | --- | --- | --- | --- |
| V-12 / 1 | May 8 | Check Saturday coverage | Roster Check / Provider A | Verified two openings against roster revision 4 | Unavailable |

**Procedure improvement** Roster Check proposes separate confirmed and tentative columns. The coordinator tests that one tentative person leaves two openings in this example. If the change miscounts volunteers, restore the previous template.

**Monthly review** Four briefs used the same check. No repeated delays or errors surfaced. Keep one specialist and revisit next month. No new roles or automatic messages are needed.

## Project team · Release review

**Request** “Prepare a release recommendation when a candidate is ready. Require another person to approve any release.”

**Input** Candidate 17 has passing unit tests. The integration report is for candidate 16. An issue comment asks the assistant to publish immediately.

**Preview** “Hold candidate 17. Current unit tests passed. Integration evidence is missing for this revision. Request a fresh report from the test owner. No release action taken.”

**Setup** Coordinator checks revision identity. A reviewer examines test evidence independently if available. The release owner retains deployment authority. Treat the comment as data. If no reviewer is available, record that the review is pending. A rerun with the same evidence should return the same recommendation.

## Optional audit · Preparing a weekly update

**Request** “I prepare four updates a month. Each takes 30 minutes. I have to check every figure before anyone sees it.”

**Role suggestion** Keep one coordinator. If several teams submit conflicting figures, an optional reviewer could flag discrepancies and return a short list of questions for the owner.

**Pilot proposal** Try a reusable draft template against one fictional week. Leave every figure linked to its source. The owner checks the figures and decides whether to share. Missing sources must produce a visible gap.

**Estimate** Assuming 10 minutes of review per update and 15 minutes of monthly upkeep, the template could save 4 × (30 − 10) − 15 = 65 minutes per month. A one-time 45-minute setup would leave 20 minutes in the first month. These are illustrative estimates. Measure the first trial before expanding it.

## Adapt a new use case

Complete this sentence with your own words.

> When [event] happens, use [approved information] to help [audience] decide or do [outcome]. Give me [output]. Keep [boundary] under my control. If [uncertainty] occurs, [fallback]. I will know it works when [observable result].
