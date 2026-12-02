<!-- dcl-shared-done: generated; edit the canonical source -->
---
description: Confirm the requested work is finished, then run the shared closeout (/log-session)
---
# /done

Run the shared session closeout.  Read `.claude/skills/done/references/log-session.md` completely and follow it.  End the turn with that file's exact step-7 closing lines as its last two lines: `Next →` and `🔴 No-go:` when the gate fails, otherwise the `🟢` line and its matching `🏁 DONE!` marker.

Its step 0 checks every item the user asked for this session before anything is logged, committed, or reported as done: small authorized leftovers get finished first; new work or a decision that is the user's stops the closeout with a resume point and one exact question.

`$ARGUMENTS`, if given, is the user's note on what he believes is finished; include it in the step-0 checklist.
