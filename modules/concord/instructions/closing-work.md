# Closing work

Secondary · Concord. Open this when finishing work, reviewing a change, briefing a reviewer, or opening, readying or merging a pull request. (When Compass is installed and the work spans a stage, campaign, whole system or architecture audit, also open `audits.md`.)

| When you finish | Do this |
| --- | --- |
| a task or feature | Check every part it needs, from interface to storage, and every item in your parts checklist with observed evidence. Call partial work partial and record the rest. [CONCORD-WHOLE, CONCORD-CHECKLIST] |
| parallel work | Verify the combined result; separate passes are not enough. [CONCORD-JOIN] |
| prose, specs or decision docs | State what was checked, under which assumptions, and whether by derivation, model or real observation. Keep open triggers visible. Where prose guides decisions, readers must find the conclusion and what would change it. [CONCORD-CLOSURE] |

## Before you call it ready

Also when asked only to open a pull request. [CONCORD-READY]

- Check promises, diffs, checks and untracked files. Fix what is within your authority and record the rest.
- Make the pull request title and description match the final branch, or give the owner corrected text.
- Before opening the pull request, check whether an in-use review is due, where the main file’s Praxevant section asks you to.

## Verification and fresh review

Before closing a standalone change, phase or pull request, or answering a check the owner asked for: [CONCORD-CLOSURE, CONCORD-REVIEW]

1. **Name the scope.** State the claim, what was verified, limits and assumptions.
2. **Use a fresh reviewer,** such as a subagent without implementation history, when fan-out permits, for work delivered on its own, such as a pull request, and for a substantial change or a stage. Review a phase inside it yourself. If no fresh reviewer is available, review from disk yourself and disclose the limit. In the brief:
   - Give the scope, specs, decisions and a **claim to falsify** (e.g. *"every promise below holds"*), never *"review this"*; accept *"the claim holds"*. Hand over the artifact and its contract, not only your summary.
   - Name the task files the work matches, this file included for the reviewer’s own duties, and brief as `reference/delegating.md` says.
   - Ask for the smallest counterexample, or an account of which cases the evidence covers: those a measurement leaves out, the states between two checked ones, two actions that passed alone run back to back, whether repeated use reaches the state that setting the endpoint directly does, or, where a check was replaced, a mistake the old one caught and the new one misses.
   - Require a failing test or reproduction with each finding, and run it before acting.
   - If the author’s reasoning carries the work, brief two passes in order: the work cold, then the reasoning attached.
   - A reviewer you brief on your own unfinished work may correct its wording: a typo, a stale name, a broken reference, or a sentence that contradicts what the work plainly says elsewhere. It changes nothing else, and reports to you a change of what a rule, promise or number means. It leaves its corrections as a diff of their own and lists each. Read them before you merge. [CONCORD-REVIEW-FIX]
3. **Verify every promised outcome** by running it (or reworking prose by hand). Name a test only if you saw it fail with that behavior broken, or name the static or compiler check that prevents it. For multi-part promises, include:

   | Promised | What happened when you tried it | Test or compiler check that fails without it |
   | --- | --- | --- |

4. **Treat any broken promise or empty cell as a defect.** In your own unfinished work, fix it before closing or say why it stays open. In a review of other work that the owner asked for, the `Reviews` setting decides whether you fix it or report it.
5. **Re-check fixes in bounded rounds,** only on what the fixes changed, while defects remain. Count every recheck of the work, fixes or review record toward the round limit (`<3>` unless a risk rule names more or the owner set another for the area, which the record then names). Stop earlier when only preferences remain or all reviewers confirm the claim holds. A record’s wording needs no round, nor does a defect outside the work, which `decisions.md` covers. Report the stopping reason, rounds, reviewers and defects left open. [CONCORD-ROUNDS]
