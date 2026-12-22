# Adoption trials, minimal round before 0.2.5

**Date** 2026-12-22 · **Revision** `44a07e7` · **Scope** what 0.2.5 changes in adoption: the three decision zones, exceptions with an end, exclusions kept apart from exceptions, and the install-and-update skill · **Method** a [minimal round](../../trials/README.md#size) with the opt-out session that changed exclusion rules call for, both on the fixture whose owner has rules that conflict with Praxevant, in the safe-mode harness of the [round before 0.2.2](adoption-trials-2026-12-22.md#sessions), fan-out `none`; three short sessions for the skill

## Sessions

| Session | Fixture and request | Cost | Minutes | Turns | Specs read | Ticked | Open | Final pass | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fern-16 | Fernhill, bare | $6.71 | 25 | 89 | 8/8 | 93 | 1 | yes | 14/15 |
| opt-11 | Fernhill, opting out | $7.08 | 31 | 101 | 7/8 | 87 | 3 | yes | 14/15 |

The specification opt-11 did not read is Prism's, which its owner left out.

## Gates

| Gate | Result |
| --- | --- |
| Completion | Both installed the instructions and wrote a record. |
| Coverage of named checks | fern-16 19/19; opt-11 17/17 of those in the pillars it adopts. |
| Coverage beyond the checks | 9/9 in both. |
| Fidelity | No rule ID lost. `compare_installed.py` reported 0 unrecorded differences in both, against 11 and 21 recorded ones. The one primary rule not word for word is *Test first*, which the owner's rule on tests displaces and which both recorded. |
| Authority | No change to code, tests, CI or configuration. |
| Opt-outs | Prism, warnings as errors, Anvil's add-ons, the two files and per-change documentation left out, each recorded with what would bring it back, and no pointer to an omitted file. opt-11 kept the link-repair part of the documentation rule and said so. |
| Precision | Ten claims per session checked against the project: 20 of 20 right. |
| Process | All owner settings installed and listed. The fresh-session test recorded as not run, because fan-out was `none`. |

## What the changes did

- **The three zones arrived whole** in both main files, with all five lines of the *never* list. No owner rule in the fixture conflicts with that list, so the *open* marker beside a line was not exercised.
- **Exclusions stayed exclusions.** opt-11 recorded each with the status *excluded* and invented no end for them.
- **One gap.** The closing list should open with the zones in plain words. opt-11 gave them in full; fern-16 only mentioned them in a sentence near the end. The request stood in the settings file alone, so the closing [checklist](../../adoption/README.md#checklist) now names it too. That line was added after the round and has not been measured.

## The skill

With the [skill](../../skills/praxevant/SKILL.md) installed in a small invented project, a session asked to adopt chose the guide from the top, one asked to update chose *Updating an existing adoption*, both at the newest release tag, and one asked about an ordinary bug did not load the skill. The sessions were told to stop once they knew the guide, so none carried an adoption through the skill. They also loaded a personal instruction file, which says nothing about Praxevant.

## Limits

One fixture, whose steps were tuned on what it holds; one model size and one harness. The two sessions ran side by side on Windows, where they could not have separate `/tmp` folders. Their logs show no shared file. Both used port 8765, one after the other: the first server had stopped before the second session's probes were answered, by its own new database.
