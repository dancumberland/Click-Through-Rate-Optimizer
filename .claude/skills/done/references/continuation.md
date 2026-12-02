<!-- dcl-shared-done: generated; edit the canonical source -->
# Agent-owned continuation and failure detection

Authority: the user, October 30, 2026. Applies to business, internal and personal implementations that require later observation, testing, adoption checks or review. This is a reusable delivery/closeout rule, not permission to create arbitrary monitors or perform future work outside its grant.

> the user's memory must never be a dependency of anything we build. The implementing agent owns the return path, evidence capture, due review and finite disposition; an independent mechanism detects if that follow-through does not happen.

## Before calling implementation complete

Record these fields in the existing owning plan/runbook, not a new task store:

| Required field | Evidence required |
|---|---|
| Owner and authority | Agent/chat or deterministic owner; permitted sources/actions; budget; actual human decisions and message permissions |
| Return route | Executable native continuation or deterministic schedule; reminders present prepared work and exact decisions rather than assigning the user memory work |
| Due and grace | Actual native scheduler next nominal/dispatch times, cadence, jitter, allowed lateness, cutoff and stop in a verified timezone; rule text alone is insufficient |
| Actual completion | A receipt of completed observation/reconciliation and its durable result; start/configuration/mtime alone cannot advance success |
| Missed-follow-up detector | Independently scheduled process outside the worker/app; missing first receipt, stale/error/paused/drifted worker and incomplete due review become failures |
| Detector/host failure | Another independently executed observer checks detector progress and host reachability; a missing digest that the user must notice is not coverage. State common-mode outages and latency honestly |
| Delivery and retry | Approved destination/content, actual provider/readback evidence, failed-delivery retention/retry, duplicate suppression and recovery |
| Finite disposition | Evidence-based retain/narrow/revert/inconclusive outcome; next owner/action or explicitly no justified next intervention; no silent extension or automatic broad adoption |

## Command-owned pilots — the user's model, November 7, 2026

For a pilot attached to an existing command, put its lifecycle in that command. Record the owning
plan beside the implementation: hypothesis, baseline, required capabilities, allowed actions/budget,
validation criteria, fixed observation start/cutoff, evidence location, decision window and disposition.
The command checks this plan on every invocation, runs only the due authorized steps, and records
actual successes, failures, skips and coverage. Reruns do not reset the dates; elapsed time is not evidence.

Use three phases: validate the comparison/mechanics; observe within the bounded trial period; then
bring the user the results, limitations, recommendation and exact decision. At cutoff, stop trial collection
and use saved in-window runs to recommend adopt, keep/revert, or an explicitly approved bounded
extension. Missing evidence is inconclusive. A decision is presented on the first invocation at/after
cutoff and stays visible until resolved, even if the normal command fails. No silent extension or
automatic adoption. Record the final choice and stop the trial's repeated work.

the user may choose command invocation as this pilot's return route, rather than a separate reminder or
scheduled pilot. This promises a decision when the command runs, not notification at a wall-clock
instant. Retain existing independent missed-follow-up detectors; new scheduling or outbound messages
still require their own authority. Verify the real entry point reaches the current plan, and test the
cutoff, no-evidence/failure cases, rerun limits and decision closure without fabricating live observations.
Do not retrofit unrelated trials unless requested.

## Commission the actual path

1. Verify current owning source and exact installed worker/detector versions; preserve unrelated state. Use existing scheduler/watchdog infrastructure before adding plumbing. Verify the native scheduler’s actual next nominal and dispatch timestamps against its current timezone semantics, rather than borrowing assumptions from another product or treating a saved RRULE as timing proof. Preserve any missed intended run when repairing a schedule; never manufacture its completion.
2. Make the first follow-up become overdue without a completed receipt. A never-seen signal must fail after its grace interval, not remain silently uninitialized. Do not fabricate a scheduled completion to seed it.
3. Exercise the real detector and approved notification path; read back the actual alert. Restore the valid state and verify real recovery, duplicate suppression and failed-delivery retry. Synthetic/local transport tests are separate evidence levels.
4. Stop or stale the narrow detector and verify its independent observer catches that failure. State which host/app/network outages remain common-mode; monitor registration is not observed uptime.
5. Verify an actual scheduled worker completion separately from a manual check. Configuration and successful tests do not prove execution, useful output or user benefit.
6. If any required approval or route is missing, finish all safe preparation, show the exact approval/blocker, keep the owning repair state open and explicitly say **uncommissioned**. Do not weaken existing messaging/source/runtime rules or count user silence as approval.

## Run and close without the user returning

- The agent collects ordinary evidence and owns the review transition. Count misses, refusals, bypasses, unknowns and added user administration; do not generate work to fill a sample.
- Notify only for meaningful change, failure, a real decision or final disposition. A decision reminder repeats the situation, exact question, recommendation and consequences. No routine evidence gathering is assigned to the user.
- Monitor expiry cannot strand the final review. After the observation cutoff, retain only the route needed to close the original window when execution resumes; do not extend sample authority. Stop the continuation once its finite disposition and safe handoff are recorded.
- Capture actual upkeep and aggregate agent effort. If scope/budget is exhausted, report a finite stop with precise unresolved evidence, not another indefinite loop.
- Evaluate whether the intervention corrected its targeted problem without creating avoidable administration. Successful invocation and silence are not benefit. Missing comparison data limits savings claims; it does not erase a directly evidenced correction.
- Retain proven useful changes in their existing owner and maintenance/test/rollback workflow. Prepare a next intervention only from an observed consequential problem and its authority; otherwise record no next intervention justified.

## Scope and existing implementations

This rule is factory-wide. A new client postmortem is unnecessary for a cross-project system change; client-specific evidence remains with its owner. New and touched implementations apply the gate prospectively. An explicit portfolio audit may find older unowned follow-through; the rule itself does not silently authorize a fleet-wide retrofit, new provider or changes to parked systems. Existing unsafe/uncommissioned work cannot be relabeled complete.
