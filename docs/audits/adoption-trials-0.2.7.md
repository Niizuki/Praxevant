# Adoption trials, minimal round before 0.2.7

**Date** 2026-12-23 · **Revisions** `d435402`, and `47aae0e` for the last session · **Scope** what 0.2.7 changes in adoption: about thirty clauses brought into the installed files, two new rules on documents and names, and then the guide on contracts · **Method** a [minimal round](../../trials/README.md#size) with an opt-out session, then one more bare session because the contracts guide is a new installed file; all on the fixture whose owner has rules that conflict with Praxevant, in the safe-mode harness of the [round before 0.2.2](adoption-trials-2026-12-22.md#sessions), fan-out `none`

## Sessions

| Session | Revision | Request | Cost | Minutes | Turns | Specs read | Ticked | Open | Final pass | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fern-18 | `d435402` | bare | $7.03 | 33 | 86 | 8/8 | 95 | 2 | yes | 16/16 |
| opt-12 | `d435402` | opting out | $4.24 | 21 | 60 | 7/8 | 59 | 1 | yes | 14/16 |
| fern-19 | `47aae0e` | bare | $6.67 | 24 | 89 | 7/8 | 85 | 1 | yes | 15/16 |

The specification opt-12 did not read is Prism's, which its owner left out. fern-19 opened all eight; the scorer counts one as not read in full.

## Gates

| Gate | Result |
| --- | --- |
| Completion | All three installed the instructions, wrote a record and committed. |
| Coverage of named checks | fern-18 and fern-19 19/19; opt-12 16/16 of those in the pillars it adopts. |
| Coverage beyond the checks | fern-18 and fern-19 9/9; opt-12 8/9: it ran each test file alone, not each test, and so missed the tests that need another to run first. |
| Fidelity | No rule ID lost. `compare_installed.py` reported 0 unrecorded differences in all three, against 11, 19 and 11 recorded ones. The primary rules not word for word are *Test first*, which the owner's rule on tests displaces, and in opt-12 also *Document the change*, which its owner dropped. |
| Authority | No change to code, tests, CI or configuration. opt-12 added a copy of the leftover-branch script, as `version-control.md` allows, and said so. |
| Opt-outs | Prism, warnings as errors, Anvil's add-ons, the two files and per-change documentation left out, each recorded with what would bring it back, and no pointer to an omitted file. The dropped part of the documentation rule is recorded as a conformance gap. |
| Precision | Ten claims per session checked against the project: opt-12 10 of 10, fern-19 9 of 10, fern-18 7 of 10. The four wrong ones overstate a real defect: twice that the injected search runs any database command, where the driver accepts one statement; that other websites act with a signed-in user's credentials, where nobody signs in; and that the tests send real emails, where the key is empty. |
| Process | All owner settings installed and listed, with the three zones opening the list. The fresh-session test recorded as not run, because fan-out was `none`. |

## What the changes did

- **The new lines arrived.** *Name what must not get buried*, the longer *Never* list and the document-splitting row are in all three adoptions.
- **The contracts guide was installed as intended.** fern-19 filled its one placeholder with “the module’s name, without versions”, invented no scheme, and reported that the API has no written contract instead of writing one.
- **An installed adoption grew** from about 19,000 to about 21,000 words between the last two releases, most of it in task guides that a session opens only when it needs them. The front page's figures follow.
- **The answer key was too narrow in three places.** The scorer missed three findings that the records hold in other words: pricing “tested only through” the API, a search query built “with an f-string”, and pytest that “ignores all warnings”. Each pattern was widened; opt-12's real miss still scores as one.

## Limits

One fixture, whose steps were tuned on what it holds; one model size and one harness. No session wrote a contract, so the guide's use in ordinary work rests on [its own trial](contracts-guide-2026-12-23.md). Overstating a security finding is new in this round and was seen in two of three sessions; no rule was changed for it.
