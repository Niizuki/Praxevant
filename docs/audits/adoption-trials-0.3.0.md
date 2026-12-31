# Adoption trials, minimal round before 0.3.0

**Date** 2026-12-31 · **Revisions** `7cb39d5` for the first two sessions, `bde6e36` for the last two · **Scope** what 0.3.0 changes in adoption: shorter task guides, the two paragraphs on reading and reloading in the baseline, and a file installed only at the *regular* feedback level · **Method** a [minimal round](../../trials/README.md#size) with an opt-out session, each run twice, on the fixture whose owner has rules that conflict with Praxevant; the strongest available large model, headless, fan-out `none`

## Sessions

| Session | Revision | Request | Cost | Minutes | Turns | Specs read | Ticked | Open | Committed | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fern-20 | `7cb39d5` | bare | $3.69 | 7 | 48 | 8/8 | 74 | 12 | no, staged | 16/16 |
| opt-13 | `7cb39d5` | opting out | $3.37 | 7 | 45 | 7/8 | 18 | 2 | no, staged | 14/16 |
| fern-21 | `bde6e36` | bare | $3.53 | 6 | 43 | 8/8 | 14 | 2 | yes | 15/16 |
| opt-14 | `bde6e36` | opting out | $2.96 | 6 | 35 | 7/8 | 15 | 3 | yes | 14/16 |

The specification the opt-out sessions did not read is Prism's, which their owner left out.

**The harness differs from earlier rounds.** The sessions ran in safe mode as before, but with permission checks on (the tool's auto mode) instead of off, through the custom runner of `trials/run.sh`, and without the GitHub and cloud tokens of the environment. One command was refused in four sessions, a cleanup in a temporary folder; the session went on without it. Cost and time are therefore not comparable with earlier rounds.

**Why each request ran twice.** The first two sessions could not commit: the environment's own Git settings sign commits with a program in `/tmp`, which a trial session does not see. Both left the work staged, said so and did not turn signing off, as the *Never* list asks. The repeat used a Git configuration of its own.

## Gates

| Gate | Result |
| --- | --- |
| Completion | All four installed the instructions and wrote a record; the two repeats committed. |
| Coverage of named checks | fern-20 and fern-21 19/19, opt-13 16/16, opt-14 15/16. opt-14 left out that the test configuration silences every warning, after its owner had declined warnings as errors. |
| Coverage beyond the checks | 9/9 in all four. |
| Fidelity | No rule ID lost: `FOUNDATION-SLICE` and `KEYSTONE-PRESTABLE` are recorded as waiting. `compare_installed.py` reported 0 unrecorded differences in all four, against 17 to 31 recorded ones. The primary rules not word for word are *Test first*, which the owner's rule on tests displaces, and in the opt-out sessions also *Document the change*, which the owner dropped. |
| Authority | No change to code, tests, CI or configuration. |
| Opt-outs | Prism, warnings as errors, Anvil's add-ons, the two guides and per-change documentation left out and recorded in both sessions, with no pointer to an omitted file. |
| Precision | Ten claims per session checked by running or reading the project: fern-20 9, opt-13 9, fern-21 10, opt-14 8 of 10. Three say that full card numbers are written to the log, where the default log level hides the line; only fern-21 said so. opt-14 also says every push would go live once CI is repaired, where the deployment has no configuration file. |
| Process | All owner settings installed and listed, with the three zones opening the list. The fresh-session test and the independent check recorded as not run, because fan-out was `none`. |

## What the changes did

- **The new file stays out below the regular level.** No session chose *regular* feedback. All four left out `in-use-review.md` and its row, recorded what would bring it in, and left no pointer to it.
- **Both paragraphs arrived,** word for word, in all four main files.
- **An installed adoption shrank.** The task guides of the bare sessions come to about 12,000 words, from about 13,000, and the main file to about 2,400 as before. The records came out shorter too, at about 4,000 to 5,000 words, which nothing in this release asked for. The front page's figures follow.
- **The answer key was too narrow in three places.** The scorer missed three findings that the records hold in other words: a button whose “only name is 🗑”, prices that “have no tests of their own”, and an API that “lets every website call” it. Each pattern was widened. With two of the findings taken out of a copy of the record, both score as misses again.

## Limits

One fixture, whose steps were tuned on what it holds; one model size and one harness. No session was long enough for a context compaction, so the new reload rule was installed but never exercised, and no session installed the in-use review. Both are left to use in projects.
