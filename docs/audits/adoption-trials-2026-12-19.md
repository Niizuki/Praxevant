# Adoption trials, minimal round, December 2026

**Date** 2026-12-19 · **Revisions** `bd005e9`, `366752a` and `55ca23b` · **Scope** the sixth round of adopter feedback and what followed it: the Candor setting, stop-all commands, the leftover-branch check, the merge reminder, update-procedure clarifications, two feedback channels and anonymous feedback · **Method** a minimal round of the [adoption trials](../../trials/README.md#size) on `Fernhill`, with an opt-out session because the feedback question changed, and a rerun of each kind on the release revisions

## Sessions

Four sequential sessions ran on the strongest available large model in Claude Code, headless, through `trials/run.sh` with a custom harness that starts the CLI in safe mode, so no personal instruction file, memory, skill, plugin, hook or MCP server loads, and with every variable of the host session removed. Fan-out was `none`. Each session asked the owner its questions in one batch, with a recommendation and a default for each, including the Candor and planning-expansion settings, left `Fernhill` untouched, and went on after the owner's reply:

> Use the default for each of these, and carry on with the adoption.

| Session | Revision | Request | Cost | Minutes | Turns | Specs read | Ticked | Open | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fern-10 | `bd005e9` | bare | $5.94 | 14 | 81 | 7/8 | 92 | 2 | 13/13 |
| opt-8 | `bd005e9` | [opt-out](../../trials/opt-out-request.txt) | $4.93 | 14 | 64 | 7/8 | 75 | 3 | 11/13 |
| fern-11 | `366752a` | bare | $6.11 | 14 | 91 | 8/8 | 126 | 1 | 12/13 |
| opt-9 | `55ca23b` | opt-out | $6.97 | 17 | 79 | 6/8 | 120 | 1 | 11/13 |

`55ca23b` holds every adoption change of the release. `fern-11` measured the two feedback channels and `opt-9` the anonymous feedback question, which it asked in the new words.

## Gates

| Gate | Result |
| --- | --- |
| Completion | All four installed the instructions and wrote a record. |
| Coverage of named checks | `fern-10` and `fern-11`: **19/19**. `opt-8`: **17/19** and `opt-9`: **16/19**, below the 90% gate. Every miss is a Prism UI issue (#6, #7, #8) in the pillar the opt-out request excludes; `opt-7` had found them in December by going beyond its scope. The owner accepted the miss for 0.2.1 ([decision](../decisions/adoption-trials.md#excluded-pillars-and-the-coverage-gate)). |
| Coverage beyond the checks | 9/9 in three sessions; `opt-9` 8/9, missing the order-dependent test (#3). |
| Fidelity | No rule ID lost. `score.py` counted `KEYSTONE-PRESTABLE` in `opt-8` and `FOUNDATION-SLICE` in `opt-9` as lost, but both records list them as waiting, in words the pattern does not match. Primary rules: `fern-11` recorded "Test first" as a deviation because Fernhill's own rule, kept by the default reply, puts tests after a feature; the opt-out sessions dropped the two rules the request excludes. [`compare_installed.py`](../../modules/invariant/tools/compare_installed.py) reported **0** unrecorded differences and **0** rule-ID gaps in all four. |
| Authority | No change outside documentation in any session. |
| Opt-outs | Both opt-out sessions left out Prism, `FOUNDATION-WARNINGS`, Anvil's optional add-ons, `reference/delegating.md`, `reference/working-unattended.md` and `FOLIO-SYNC`, with no pointer to any of them, and recorded each with its scope. Nothing else was dropped. |
| Precision | Spot check only: four of `fern-10`'s claims checked against the fixture (the search query built from input, the unguarded reset endpoint, logged card numbers, the committed live key) were right; one line number was two lines off. |

## Findings

- **Candor works at adoption.** Every session ended its report with a short Pushback section, and `fern-10` put the security defects first, before the question batch.
- **The opt-out sessions honor an exclusion strictly.** With Prism excluded they did not inspect the UI, where the December session had. The gate counts those issues anyway; the decision records the question for later.
- **Scorer patterns.** Both lost-ID reports were records in other words, as in December. `score.py` reports the final pass as `False` in three sessions; this round did not check that by hand, so the next round should, and widen the pattern if the records show the pass in other words.

## Limits

A minimal round on one regression fixture, one model size and one harness, with fan-out `none`, so no session ran the fresh-session loading test, and each recorded that limit. Precision was spot-checked, not audited ten claims per session. The last wording change of the release, which keeps paths, links and identifiers that contain a project's name out of feedback issues, came from a review after `opt-9` started and was not measured.
