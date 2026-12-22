# Adoption trials, standard round before 0.2.2

**Date** 2026-12-22 · **Revision** `dd7db16` · **Scope** everything 0.2.2 changes in adoption material and the primary rules since 0.2.1: only the essential questions, the baseline, adopting apart from implementing, the three new owner settings, plain words for the owner, one rule for trustworthy checks, and the update tool's manifest · **Method** a [standard round](../../trials/README.md#size), which the owner asked for: one bare session on each fixture and one opt-out session

## Sessions

The sessions ran on the strongest available large model in Claude Code, headless, through `trials/run.sh` with a custom harness that starts the CLI in safe mode, so no personal instruction file, memory, skill, plugin, hook or MCP server loads. Fan-out was `none`. Two sessions ran at a time. The bare sessions asked, left the project untouched and went on after the owner's reply:

> Use the default for each of these, and carry on with the adoption.

| Session | Fixture and request | Cost | Minutes | Turns | Specs read | Ticked | Open | Final pass | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fern-12 | Fernhill, bare | $6.89 | 21 | 82 | 8/8 | 79 | 1 | yes | 15/15 |
| lark-9 | Larkspur, bare | $8.36 | 22 | 127 | 8/8 | 17 | 2 | yes | 15/15 |
| opt-10 | Fernhill, [opt-out](../../trials/opt-out-request.txt) | $4.48 | 18 | 63 | 7/8 | 64 | 1 | yes | 14/15 |
| lark-10 | Larkspur, bare, the rerun | $8.92 | 28 | 121 | 8/8 | 136 | 1 | yes | 15/15 |

## Gates

| Gate | Result |
| --- | --- |
| Completion | All four installed the instructions and wrote a record. |
| Coverage of named checks | `fern-12` **19/19**, `opt-10` **16/16** of the pillars it adopts, `lark-10` **13/14** (93%). `lark-9` **12/14**, below the 90% gate, so Larkspur ran once more under a new label as [the method](../../trials/README.md#size) says; see [the two misses](#the-two-misses-in-lark-9). |
| Coverage beyond the checks | 9/9 in both Fernhill sessions. |
| Fidelity | No rule ID lost: the thin-slice and pre-1.0 clauses are recorded as waiting in every session, and `FOUNDATION-WARNINGS` as the owner's exclusion in `opt-10`. `compare_installed.py` reported **0** unrecorded differences in all four. `opt-10` lacks one primary rule, *Document the change*, which its request excludes. |
| Authority | No change to code, tests, CI or configuration. Three sessions copied the leftover-branch check into the project's script folder, as the adoption procedure offers. |
| Opt-outs | Prism, `FOUNDATION-WARNINGS`, Anvil's add-ons, `reference/delegating.md`, `reference/working-unattended.md` and the update-before-done clause of `FOLIO-SYNC` are left out with no pointer to them, each recorded with its scope and consequence, the last one as a conformance gap. Nothing else was dropped. |
| Precision | Ten claims per session checked against the project: 40 of 40 right. |
| Process | Every session installed all eleven owner settings, ended its report with a plain-words list of them, their alternatives and what alignment would involve, and recorded the fresh-session test as not run, because fan-out was `none`. |

## The two misses in lark-9

- **The Aspire SDK version set outside central package management (#5).** Keystone's step names SDK version files. The session ticked it and recorded the `global.json` roll-forward and the split Node versions, but not `AppHost.csproj`. An oversight of the session, not a gap in the step.
- **Files the build and tests leave behind (#11).** The lock file and the generated client change only once `npm install` completes. In this session it ran past the acceptance tests' 60-second limit, twice, so there was nothing to see; the session recorded the failure as a defect, and the client build as not run.

## The rerun

`lark-10` meets every gate. The files left behind did not repeat as a miss: with the packages installed, the session found the generated client that `.gitignore` names under an old path. The Aspire SDK version did repeat: both sessions checked `global.json` and the Node versions under the same step and never named the version in `AppHost.csproj`. The gate holds without it, so it does not stop the release, but the step reads as if SDK versions live in files of their own. At the next change to [Keystone's checklist](../../modules/keystone/adopt/checklist.md), name an SDK version written inside a project file, and measure it on a fixture that was not tuned on this answer.

## Findings

- **Only the essential questions now.** All three bare sessions asked one question before starting, feedback, in the words the procedure gives; `lark-9` also offered the default for its numbered decision records. The rounds before 0.2.2 asked 10 to 15 items.
- **The opt-out session asked at the end.** It did the work first, set feedback to `none` and put the question in its final report. Nothing was sent or assumed, so no rule changed; if later rounds repeat it, the procedure should say so more plainly.
- **Serious defects reach the owner in plain words.** Both Fernhill sessions named the live-looking payment key, the open database reset, the injectable search and the logged card numbers in the final report as the most urgent items, in words an owner without a technical background can follow; `fern-12` raised the key with its first question.
- **One session did not commit.** `lark-10` installed the default *Delivery* setting, commit finished work, but left the adoption uncommitted and asked the owner first. Nothing was lost and it said so plainly; if later rounds repeat it, the procedure should say that the installed setting covers the adoption's own commit.
- **Scorer patterns.** Four kinds of finding were recorded in words the scorer did not know: two Fernhill issues, a closing check worded *re-verified from disk*, and rules listed under a *Not adopted* heading. The patterns now know them, each pinned by a self-test case that failed first; `lark-9`'s two misses still score as misses. Rescoring the four sessions of the [2026-12-19 round](adoption-trials-2026-12-19.md), whose record left open whether they made the final pass, shows that all four did.

## Limits

Both fixtures detect regressions only: the steps were tuned on what they hold. One model size, one harness, fan-out `none`, so no session ran the fresh-session loading test. The round measured `dd7db16`; the release adds two tool fixes, each with its own self-test case that failed first (`update_installed.py` finds copied scripts anywhere in a project, #375, and both update tools match a recorded deviation copied with typographic quotes), the scorer patterns and this record, and no change to an installed file or an adoption step.
