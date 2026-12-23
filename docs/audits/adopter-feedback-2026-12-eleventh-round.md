# Adopter feedback, December 2026, eleventh round

**Date** 2026-12-23 · **Sources** issues #397 and #398 in Niizuki/Praxevant-dev: the two halves of one in-use evaluation of five delegate tasks by a .NET simulation game with a Godot client, read at 0.2.6; three of the five are `self-reviewed` · **Method** each finding evaluated as [What Praxevant does with it](../../modules/invariant/feedback.md#what-praxevant-does-with-it) describes, against the rules at `a0d91c0`, before anything changed

| Finding | Evaluation and disposition |
| --- | --- |
| #397.1 A brief carried older wording of the lines on re-reading, and its delegate loaded about 94 KB of rules three times | **Changed differently.** The current wording, by section and without files whose work is done, would have spared most of it, as the reporter says. They suggest one file that a brief names instead of a copy in each brief; but a delegate keeps to its brief, which is why the lines stand in it. `delegating.md` now says to copy them from the file each time, not from an earlier brief. |
| #397.2 Two delegates read the main file from disk although the harness had already loaded it; one compared the copies instead and missed nothing found | **Rule kept.** Comparing files on disk does not show what was loaded, and one good outcome does not make it safe. A coordinator who knows both copies are identical may already leave the step out. |
| #397.3 A delegate slept 21 times, 52 minutes in all, waiting for work whose end its tool announces | **Already covered** since 0.2.5 by the lines for briefs; this brief had the older ones (#397.1). |
| #397.4 A reviewer left planted mistakes until last and was interrupted before the first | **No change.** One case, reported honestly as not converged. The order of a review's checks depends on the claim. |
| #398 What worked: failing references investigated instead of renewed, stopping at a decision, planted mistakes showing a blind test, claims to falsify, a document checked like code, an interrupted review reported as such | **Kept.** One of its cases, a planted mistake no test caught, supports the new clause in `proving-tests.md` to name such a mistake in the report. |

## Limits

The figures are the adopter's own and were not reproduced.
