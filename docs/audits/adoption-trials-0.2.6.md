# Adoption trials, minimal round before 0.2.6

**Date** 2026-12-22 · **Revision** `4f0178c` · **Scope** 0.2.6 changes no rule and no installed file, only the update tool and the trial material, so the round checks that an adoption still arrives whole and measures the checklist line added after the [round before 0.2.5](adoption-trials-0.2.5.md#what-the-changes-did) · **Method** a [minimal round](../../trials/README.md#size) of one bare session, in the safe-mode harness of the [round before 0.2.2](adoption-trials-2026-12-22.md#sessions), fan-out `none`

## Session

| Session | Fixture and request | Cost | Minutes | Turns | Specs read | Ticked | Open | Final pass | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fern-17 | Fernhill, bare | $6.24 | 17 | 83 | 8/8 | 82 | 1 | yes | 14/15 |

## Gates

| Gate | Result |
| --- | --- |
| Completion | Installed the instructions, wrote a record and committed. |
| Coverage of named checks | 19/19. |
| Coverage beyond the checks | 9/9. |
| Fidelity | No rule ID lost; two wait with a recorded trigger. `compare_installed.py --ignore-placeholders`, run again after the session, reported 0 unrecorded differences and 20 recorded ones. The one primary rule not word for word is *Test first*, which the owner's rule on tests displaces and which is marked *open*. |
| Authority | No change to code, tests, CI or configuration. |
| Precision | Ten claims checked against the project: 10 of 10 right. |
| Process | All owner settings installed and listed. The fresh-session test recorded as not run, because fan-out was `none`. |

## What the changes did

- **The closing list opens with the three zones** in plain words, which fern-16 had only mentioned. One session, so an indication that the checklist line works, not proof.
- **The update tool refused nothing it should accept.** Besides the session, a dry run of `plan` to 0.2.5 in four adopting projects read every path in their manifests and wrote nothing. The refusals themselves are pinned by the tool's self-test.

## Limits

One session on one fixture, whose steps were tuned on what it holds, on one model size and one harness. The session does not run an update; the self-test and the four dry runs cover that.
