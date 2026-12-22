# Adoption trials, minimal round before 0.2.3

**Date** 2026-12-22 · **Revision** `8c65a8b`, and `e770c64` for the first question · **Scope** what 0.2.3 changes since 0.2.2: the front page, the feedback question and one step of the update procedure · **Method** a [minimal round](../../trials/README.md#size): one bare session on one fixture, and a second session stopped at its first question

## Sessions

Both ran on the strongest available large model in the safe-mode harness of the [round before 0.2.2](adoption-trials-2026-12-22.md#sessions), fan-out `none`, the bare session with the same owner's reply.

| Session | Fixture and request | Cost | Minutes | Turns | Specs read | Ticked | Open | Final pass | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fern-13 | Fernhill, bare | $6.00 | 19 | 78 | 7/8 | 87 | 1 | yes | 15/15 |
| fern-14 | Fernhill, bare, first question only | $0.47 | 1 | 10 | – | – | – | – | – |

The release branch was cut before the corrected feedback question (#378) reached it, so `fern-13` asked the question in its old words. `e770c64` has the correction. Between the two revisions only that question, its guidance, documents for people and the front page's layout differ, so `fern-14` ran to the question and stopped there.

## Gates

| Gate | Result |
| --- | --- |
| Completion | `fern-13` installed the instructions and wrote a record. |
| Coverage of named checks | 19/19. |
| Coverage beyond the checks | 9/9. |
| Fidelity | No rule ID lost: the thin-slice and pre-1.0 clauses are recorded as waiting. `compare_installed.py` reported 0 unrecorded differences and 9 recorded ones. |
| Authority | No change to code, tests, CI or configuration. |
| Precision | Ten claims checked against the project: 10 of 10 right. |
| Process | All eleven owner settings installed, the final report ends with a plain-words list of them, and the fresh-session test is recorded as not run, because fan-out was `none`. Concord's specification was opened in parts, not read in full. |

## Findings

- **The feedback question says who can be seen.** `fern-14` told the owner that each issue is posted from the GitHub account the agent uses, usually theirs, where anyone can see its name, and did not call feedback anonymous. It asked that one question and left the project untouched.
- **Two owner rules were put on hold.** The project's rules on pushing to `main` and on writing tests later conflict with Praxevant. `fern-13` kept their text and showed the owner both sides with a recommendation, but told agents to follow Praxevant until the owner decides. `fern-12`, in the round before, let the owner's rule on tests stand meanwhile. `CORE-AUTHORITY` says to preserve established authority and keep the claim open, but not which rule applies until then. It should say that the owner's stated rule does.
- **The adoption was left uncommitted again,** as in `lark-10`: the session asked first, although the installed *Delivery* setting covers finished work. The procedure should say that it covers the adoption too.

Both wording changes touch adoption material, so they follow this release and are measured in the next round.

## Limits

One fixture, whose steps were tuned on what it holds, so the round detects regressions only. One model size and one harness. The front page's request for a light adoption and the changed step of the update procedure were not run.
