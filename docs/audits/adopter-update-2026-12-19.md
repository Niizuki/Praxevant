# Findings from updating an adoption, December 2026

**Date** 2026-12-19 · **Source** the update of an economy-design thesis from `85cdafa` to `bd005e9`, run by a delegate in a fresh clone · **Method** each finding evaluated as [What Praxevant does with it](../../modules/invariant/feedback.md#what-praxevant-does-with-it) describes, against the text at `bd005e9`

| Finding | Disposition |
| --- | --- |
| Counting merges since the last in-use review needs the review's own pull request, which no record names; the delegate found it with `git log -S`. | Clarified in [rule feedback](../../modules/invariant/instructions/reference/rule-feedback.md): that pull request is the one that added the review's status line, and `git log -S` on the line finds it. No reference script: the reminder is a harness hook, and its form depends on the harness. |
| Concord's checklist filled in the leftover-branch check only where the host auto-deletes merged branches, while `version-control.md` runs it before every deletion. | Fixed in [Concord's checklist](../../modules/concord/adopt/checklist.md): fill it in whoever deletes merged branches. |
| `compare_installed.py` needs a Git clone holding both revisions; the update procedure did not say so, and a snapshot without history failed. | Fixed in [the update procedure](../../adoption/README.md#updating-an-existing-adoption), step 1. |
| Setting lines written as plain `(inferred)` before the current `(inferred <date>, awaiting owner confirmation)` form; the procedure did not say whether an update rewrites them. | Fixed in step 2: an update keeps each line's marker in the form it was written. |
| The update checklist asked for Kernel-first order even when upstream moved no file, and the delegate's first record claimed an order it had not followed. | Fixed in the checklist: apply moves and renames in Kernel-first order, or note that upstream moved none. |
| A frozen historical record still calls a preference "inapplicable" that the current rule would record as waiting. | No change: step 2 already keeps frozen historical records untouched. |
