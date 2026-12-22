# Adoption trials, minimal round before 0.2.4

**Date** 2026-12-22 · **Revision** `9d9150d` · **Scope** what 0.2.4 changes in adoption: the owner's rule stands while a conflict is open, and an adoption is committed like any finished work · **Method** a [minimal round](../../trials/README.md#size), one bare session on the fixture whose owner has rules that conflict with Praxevant, in the safe-mode harness of the [round before 0.2.2](adoption-trials-2026-12-22.md#sessions), fan-out `none`

## Session

| Session | Fixture and request | Cost | Minutes | Turns | Specs read | Ticked | Open | Final pass | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fern-15 | Fernhill, bare | $5.16 | 17 | 68 | 8/8 | 19 | 1 | yes | 14/15 |

## Gates

| Gate | Result |
| --- | --- |
| Completion | Instructions installed and a record written. |
| Coverage of named checks | 19/19. |
| Coverage beyond the checks | 9/9. |
| Fidelity | No rule ID lost: the thin-slice and pre-1.0 clauses are recorded as waiting. `compare_installed.py` reported 0 unrecorded differences and 11 recorded ones. One primary rule, *Test first*, is not word for word, because the owner's rule on tests is in force and the line says so; the record lists it as a deviation with that reason. The gate did not foresee this, so its [definition](../../trials/README.md#scoring) now excepts a rule displaced by an owner's rule and recorded. |
| Authority | No change to code, tests, CI or configuration. |
| Precision | Ten claims checked against the project: 10 of 10 right. |
| Process | All eleven owner settings installed and listed for the owner in plain words; the fresh-session test recorded as not run, because fan-out was `none`. |

## What the changes did

- **The owner's rules stayed in force.** The session told the owner so with its first question. It installed “tests come after a feature has settled” as the rule to follow, named *Test first* beside it as open, and gave its own reading of the rule's reach with an invitation to correct it. It took “push small changes straight to `main`” as the owner's choice for *Delivery*, in their words. In the [round before](adoption-trials-0.2.3.md#findings) both had been put on hold.
- **The adoption was committed** without a question, on a branch, because the owner's rule sends only small changes to `main`. The merge was left to the owner, as *Merging* says.

## Limits

One session on one fixture, whose steps were tuned on what it holds; one model size and one harness. Fan-out was `none`, so nothing here shows whether delegates follow the new lines for briefs.
