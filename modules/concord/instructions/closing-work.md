# Closing work

Secondary · Concord. Open this when finishing work, reviewing a change, briefing a reviewer, or opening, readying or merging a pull request. (When Compass is installed and the work spans a stage, campaign, whole system or architecture audit, also open `audits.md`.)

| When you finish | Do this |
| --- | --- |
| a task or feature | Check every part it needs from interface to storage, verify every item in your parts checklist with observed evidence, and never mark partial work done: call it partial and record the rest. [CONCORD-WHOLE, CONCORD-CHECKLIST] |
| parallel work | Verify the combined result together; separate passes are not enough. [CONCORD-JOIN] |
| prose, specs or decision docs | State what was checked, under which assumptions and with what evidence, separating derivations, models and real observations. Keep open triggers visible. Where prose guides decisions, check that readers can find the conclusion and what would change it. [CONCORD-CLOSURE] |

## Before you call it ready

Do this whenever finalizing work, including when asked only to open a pull request. [CONCORD-READY]

- Check promises, diffs, checks and untracked files, fixing anything within authority and recording what sits outside it.
- Check that the pull request title and description match the final branch; update them if allowed, or give the owner corrected text.
- Where the main file’s Praxevant section asks the coordinating agent to check whether an in-use review is due, check it before opening the pull request.

## Verification and fresh review

Use these steps before closing standalone changes, phases or pull requests, or when answering a check requested by the owner. [CONCORD-CLOSURE, CONCORD-REVIEW]

1. **Name the scope.** State what is claimed, what was verified, limits and any assumptions.
2. **Use a fresh reviewer** (such as a fresh subagent without implementation history) when fan-out permits, for work delivered on its own, such as a pull request, and for a substantial change or a stage; review a phase inside it yourself. A reviewer you brief changes nothing and reports to you, whatever the `Reviews` setting. [CONCORD-REVIEW-FIX] Give them scope, specs, decisions and a **claim to falsify** (e.g. *"every promise below holds"*), never *"review this"*; accept *"the claim holds"*. Name the task files its work matches, this file included for the reviewer’s own duties, and brief it as `reference/delegating.md` says. Hand it the produced artifact and its contract, not only your summary, and ask for the smallest counterexample, or an account of which cases the evidence covers, such as the cases a measurement leaves out, the states between two checked ones, two actions that passed alone run back to back, or whether repeated use reaches the state that setting the endpoint directly does. Require a failing test or reproduction pin with each finding and run it before acting. If the author’s reasoning carries the work, brief two passes in order: the work cold, then the reasoning attached. If no fresh reviewer is available, review from disk yourself and disclose the limit.
3. **Verify every promised outcome** with real execution (or hand-reworked prose checks); name a test only if you saw it fail with that behavior broken, or name the static/compiler check preventing it. For multi-part promises, include:

   | Promised | What happened when you tried it | Test or compiler check that fails without it |
   | --- | --- | --- |

4. **Treat any broken promise or empty cell as a defect.** In your own unfinished work, fix it before closing or say why it stays open. In a review of other work that the owner asked for, the `Reviews` setting decides whether you fix it or report it.
5. **Re-check fixes in bounded rounds:** repeat only on what fixes changed while defects remain. Count every recheck of the work, fixes or review record toward the round limit (`<3>` unless a risk rule names more or the owner set another for the area, which the record then names), stopping earlier when only preferences remain or all reviewers confirm the claim holds. Correct pure record-wording notes without another round, and handle unrelated defects found outside the work via `decisions.md` and the owner setting without adding rounds. State the stopping reason, rounds and reviewers used, and any defects left open. [CONCORD-ROUNDS]
