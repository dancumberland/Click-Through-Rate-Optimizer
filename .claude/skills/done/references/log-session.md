<!-- dcl-shared-done: generated; edit the canonical source -->
---
description: Confirm the requested work is finished, then close the scoped unit: preserve unrelated state, commit and push owned changes, and verify every required dependency
---
<!-- DCL-SOURCE:dcl.agent.closeout@1 -->
# Shared session closeout

**Closing lines (read first).**  Every `/done` and `/log-session` turn ends with one of these exact pairs as its last two non-empty lines.  Any text may come before the pair; nothing comes after it.  Leave a blank line between the two so the last line always shows on its own line.  Step 7 governs which pair applies and what the report must say; if this summary and step 7 ever differ, step 7 wins.  A Stop gate blocks a closeout turn that ends any other way.

If the gate fails, end with these two lines and print no DONE marker anywhere:

```text
Next → <the single action the user must take>
🔴 No-go: <why>
```

If every gate passes except a change still waiting on the automatic merge (sweeper-pending), end with the green line, then the first marker when a session log was written or the second when none was:

```text
🟢 Safe to archive — saved; <what changed, in plain words> finishes on its own, nothing needs you
🏁 DONE! SESSION LOGGED + COMMITTED + PUSHED (finishing on its own)! 🙌
🏁 DONE! COMMITTED + PUSHED (finishing on its own, no log needed)! 🙌
```

In a chat a scheduled job reuses, that green line starts `🟢 Safe to close, don't archive — saved;` instead (step 7).

If the full scoped gate passes, end with the green line, then the first marker when a session log was written or the second when none was:

```text
🟢 Go — <parked state; nothing needs you>
🏁 DONE! SESSION LOGGED + COMMITTED + PUSHED! 🙌
🏁 DONE! COMMITTED + PUSHED (no log needed)! 🙌
```

This procedure ends with the line `End of the shared session closeout.`  If you have not reached that line, you stopped reading early; read the rest before you act.

Run this after a substantive unit of work.  The requested outcome for the unit being closed and its required dependencies define the boundary; the current directory does not.

The closeout boundary is the completed unit handled in the current session, not every later phase in a multi-session project.  A future phase, external prerequisite, or intentionally parked follow-on does not enlarge the boundary when its state and next action are durably recorded.  It blocks closeout only when it is required for the outcome being claimed for this unit.

## 0. Confirm the requested work is finished

Before any closeout write, list everything the user asked for in this session, including mid-session additions, from the conversation, `ACTIVE_WORK.md` and the task list.  Mark each item verified, done but unverified, unfinished, parked, or waiting on the user.  Put that checklist in the step-7 report, one line per item, right after the outcome.

- Done but unverified, or a small leftover already in scope and authorized (a verification, a commit, a test re-run): finish it now, then continue.
- Parked, or a later phase outside this unit, with a durable resume point: it does not block.
- Unfinished new work, or a decision that is the user's: write no session log and claim no completion.  Save the resume point where step 2 routes resume-now state, ask the exact standalone question, and end with the step-7 No-go lines.

## 1. Build the touched-system ledger

List every repository, global file, runtime mirror, service, and monitor changed for this unit.  For each repository, record the canonical branch, owned files or hunks, required feature commit, expected upstream, and whether the repository workflow expects a push.  Classify remaining dirty state as owned, overlapping/uncertain, or demonstrably unrelated.

Stop the affected lane if ownership is uncertain, a hunk overlaps concurrent work, or a required dependency cannot be identified.  Preserve unrelated state and explain it only when it affects the outcome or completion verdict.

## 2. Triage the durable record

Route each result once:

1. Every-session knowledge goes to the applicable small memory index or canonical instruction source.
2. Resume-now state goes to `ACTIVE_WORK.md`.
3. A reusable procedure goes to its skill or operating source.
4. Write a 15–25 line session log only for a decision whose reasoning is absent from the diff, a costly non-obvious gotcha, unfinished handoff detail, or useful investigation with no commit.

If none applies, say `No log — the commit and durable sources carry the result.`  Refresh the session index only when a log was written.  Trivial answers and pure read-only checks need no lifecycle write.

### Enrolled monthly learning pilot

Active pilot: closeout/skill-builder/process-feedback use `Project_Management/Learning_Review/PROTOCOL.md`. When inactive, expired or uncommissioned, no capture. Preserve canonical owners and current authority.

## 3. Prepare owned repository changes

For each touched repository:

1. Inspect status and the exact owned diff.  Check remote branches before concluding relevant work is absent.
2. Stage only owned files or hunks.  Never use `git add -A` in `~/.claude` or a repository with unrelated state.  Never absorb old untracked files merely to make the tree look clean.
3. Scan the staged content for secrets and inspect the staged diff.
4. If a manifested `TODO.md` is staged, run `python3 ~/.config/skillshare/skills/pm/aggregator.py validate-staged` from that repository.  Never bypass its shared pre-commit hook.  A new or changed open P1 needs `owner:` and `lane:`; Dan-focus P1s also need `owner:dan lane:focus chosen:YYYY-MM-DD`.
5. Run the tests and validation required by the target repository and change risk.
6. Commit with a specific, searchable message.  On shared code, use the approved feature branch; content/context repositories follow their documented canonical-branch workflow.

Do not merge unrelated feature branches.  Merge or rebase only work required for this outcome, resolving conflicts inside the owned boundary.

## 4. Push under the approved authority

the user approved proactive verified cross-project pushes on 2026-09-09.  Push each owned commit when its target repository's normal workflow expects a push, including Project Management changes to client, sales, or content sources.  A separate “push” turn is not required.

Before pushing, fetch the relevant remote and compare the canonical branch.  If the upstream advanced, rebase or fast-forward only when the owned boundary remains clear; otherwise stop with the exact conflict.  Outbound-message confirmation and external publication gates are independent and remain unchanged.

## 5. Update applicable project state

Update `TODO.md` and `ACTIVE_WORK.md` only when they govern the substantive work:

- Move a completed TODO through the canonical helper when available, preserving its identifier and using `completed:YYYY-MM-DD`.
- Move the matching active-work item to its completed section or save a concise resume point if work remains.
- Keep `ACTIVE_WORK.md` compact; Git and session logs carry history.

Never sweep or commit an unrelated CoreContext, client, sales, content, or configuration change simply because closeout ran.

## 6. Verify the scoped completion boundary

For authorized persistent file deliverables, run the scoped handoff gate in `.claude/skills/done/references/deliverables.md`: use project-level `START_HERE.html` only when needed, update an existing entry point only when its listed outputs or handoff state changes, and verify direct artifact links and status. Include the direct artifact link and applicable Finder handoff for authorized saved outputs. Preserve dependency-bound paths.

Judge the unit being closed separately from the broader project or roadmap.  A broader project may remain incomplete, blocked, or waiting while this unit passes closeout, provided the unfinished work is not a dependency of the claimed unit and has a durable resume point.

For every touched repository:

1. Fetch the relevant upstream when remote synchronization is part of the completed outcome.
2. Prove the intended commit is an ancestor of the canonical production/default branch.  The one exception is **sweeper-pending** (below); it never permits claiming the work is on the default branch.
3. Prove every owned path or hunk is committed; list unrelated remaining state without treating it as owned failure.
4. Prove the canonical branch has the expected relationship to upstream.  A workflow that requires push must be exactly synchronized in both directions.
5. Re-run the outcome check that demonstrates the requested behavior works.
6. Release each temporary working copy this unit made once its work is pushed: `python3 ~/.local/share/fleet-watchdog/work_root_hygiene.py --release <path>` (removes it, or queues it if a session is still inside; never `--force`).

For anything needing observation over time, apply `.claude/skills/done/references/continuation.md` before claiming implementation complete. Verify a named agent owner, executable return trigger, actual completed-work signal, due/grace interval, independently scheduled missed-follow-up detector, tested failure/alert/recovery path, monitor-loss coverage and finite evaluation/next disposition. The detector must catch a never-run first follow-up; neither a schedule/configuration timestamp nor a human noticing a missing digest is proof. Preserve outbound/credential/source authority: prepare a concrete approval item where required, retain agent-owned repair/resume state, and label any unverified route uncommissioned. the user must never have to remember, reconstruct evidence or return to start the next phase.

**Sweeper-pending (a third passing state).**  The PR sweeper (`Project_Management/fleet-watchdog/pr_sweeper.py`; see `CoreContext/8_Systems/SYSTEMS.md`) merges clean agent PRs every 15 minutes, so closeout often runs first.  Step 2 may then be replaced by this live check, never assumed:

- every owned change is committed; after a fetch, `HEAD` equals `@{upstream}`;
- `gh pr view <N> --repo <owner/name> --json state,isDraft,mergeable,mergeStateStatus,statusCheckRollup,headRefOid` shows open, not draft, `MERGEABLE`, `CLEAN`, no failing check, and the pushed commit;
- `python3 ~/Documents/Work/Project_Management/fleet-watchdog/pr_sweeper.py --eligibility <owner/name>#<N> --expect-head <pushed sha>` (read-only) prints `merge-now` or `sweeper-pending` (clean, only the quiet window remains).  Either qualifies; no re-run is needed.  The sweeper owns eligibility (owners, the user as author, `hold` labels, the website passing-test rule, the window length); restate none of it.  `not-eligible` or a non-zero exit means the PR does not qualify.

Never run the sweeper to merge or merge the PR yourself.  Any other outcome is a failed gate.

Also verify every affected global artifact, release state, service, integration, and watchdog.  The gate fails for an owned uncommitted, unpushed, unmerged, undeployed, unmonitored, or unverified dependency of the unit being closed; a log or commit alone never proves completion.

Scoped completion may pass with disclosed unrelated state only when evidence shows it has no dependency on the outcome.  If dependency is uncertain, treat it as blocking.

## 7. Report

**Settle the T3 thread (the user, 2026-12-17).**  When the gate passes, the session runs in a T3 Code thread, and the user ran `/done` or `/log-session` himself, call `t3_thread_organize` with `action: "settle"` and no `threadId` just before the final report.  Load the tool first if it is deferred.  T3 settles the thread when the turn ends; nothing is deleted, and a new message brings it back.  Leave the thread open when the gate fails, a question or approval here still needs the user, work or monitoring is still running here, the user asked to keep it open, or this is a subagent or child thread.  If the call fails, say so in one line; it never changes the verdict.  Outside T3 Code, skip this silently.

State the outcome first, then the most important evidence and any preserved unrelated state.  Give two or three concrete next steps only when useful.  Keep git housekeeping out of the report (the user, 2026-12-01): say what changed in plain words, not branches, commits, pull requests or merges, and mention git only when the user must act.

If the gate fails, end with exactly:

`Next → <the single action the user must take>`

`🔴 No-go: <why>`

Print no green verdict, trophy, `DONE`, `SESSION LOGGED`, or `COMMITTED + PUSHED` claim.

If every other step-6 gate passes and the only difference is that a touched repository is sweeper-pending (verified as described in step 6), end with exactly this line, naming the change in plain words, followed by the matching marker:

`🟢 Safe to archive — saved; <what changed, in plain words> finishes on its own, nothing needs you`

`🏁 DONE! SESSION LOGGED + COMMITTED + PUSHED (finishing on its own)! 🙌` when a log was written, or `🏁 DONE! COMMITTED + PUSHED (finishing on its own, no log needed)! 🙌` when none was.

Say in plain words that the change is not live yet and will finish on its own; keep pull request numbers, branches and repository names out of the report.  Never say or imply it has landed, merged, or gone live until it has.  If more than one touched repository is sweeper-pending, name each change on the green line.

**Chats a scheduled job reuses (the user, 2026-12-24).**  If this chat opened with a scheduled job's prompt, or `list_scheduled_tasks` shows an enabled task tied to this thread, the job will run here again.  Whether it survives its chat being archived is untested, so never call the chat safe to archive.  Put this line directly above the closing pair, green or red: `💬 Chat: don't archive before <date the job ends>`, or `💬 Chat: don't archive while <job> runs` when it has no end date.  On the sweeper-pending line, write `Safe to close, don't archive` in place of `Safe to archive`.  Every other chat keeps the wording above.

If the full scoped gate passes and a session log was written, end with exactly:

`🟢 Go — <parked state; nothing needs you>`

`🏁 DONE! SESSION LOGGED + COMMITTED + PUSHED! 🙌`

If the full scoped gate passes and no log was warranted, use the same green line followed by exactly:

`🏁 DONE! COMMITTED + PUSHED (no log needed)! 🙌`

End of the shared session closeout.
