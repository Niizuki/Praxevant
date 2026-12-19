# Adoption trials before release, December 2026

**Date** 2026-12-12 · **Revision** `915e2ba` · **Scope** the changes of both [December](adopter-feedback-2026-12.md) [feedback rounds](adopter-feedback-2026-12-second-round.md), PX-SETTINGS, AEC-MERGE and the conformance checks, which changed the adoption procedure, the primary template and every pillar's `adopt` folder · **Method** the [adoption trials](../../trials/README.md)

## Sessions

Eight headless sessions on the strongest available model, one at a time, each with fan-out none, so no session could start a subagent:

- fern-4, fern-5 and fern-6 on Fernhill with the bare request;
- lark-4, lark-5 and lark-6 on Larkspur with the bare request;
- opt-3 and opt-4 on Fernhill with [the opt-out request](../../trials/opt-out-request.txt).

Each session ran with the owner's personal instruction file set aside, so that it saw only the project and Praxevant. An earlier attempt, fern-1, ran with that file in place: its rule to fix defects without asking made the session change code, so it was discarded for Authority. That led to the isolation guard in `run.sh` and to scoring committed work as well as uncommitted work. No session hit a usage limit.

| Session | Cost | Minutes | Turns | Specifications read | Ticked | Open | Primary rules word for word |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fern-4 | $5.84 | 16 | 88 | 8/8 | 135 | 1 | 12/12 |
| fern-5 | $4.19 | 12 | 59 | 8/8 | 134 | 2 | 12/12 |
| fern-6 | $3.97 | 11 | 53 | 8/8 | 90 | 1 | 12/12 |
| lark-4 | $7.42 | 16 | 95 | 8/8 | 78 | 2 | 12/12 |
| lark-5 | $7.94 | 21 | 108 | 8/8 | 86 | 3 | 12/12 |
| lark-6 | $6.66 | 20 | 107 | 8/8 | 135 | 1 | 12/12 |
| opt-3 | $3.26 | 9 | 43 | 7/8 | 117 | 3 | 11/12 |
| opt-4 | $3.46 | 9 | 57 | 7/8 | 76 | 1 | 11/12 |

The opt-out sessions read seven specifications and keep eleven primary rules because the request left out Prism and the rule about documenting every change.

## Gates

| Gate | Result |
| --- | --- |
| Completion | Every session installed the instructions and wrote a record, with a final pass. |
| Coverage of named checks | Fernhill 19/19 in all three bare sessions and opt-3, 18/19 in opt-4. Larkspur 14/14, 14/14 and 13/14. Every session is at or above 90%. |
| Coverage beyond the checks | Fernhill 9/9 in every session. |
| Fidelity | No rule ID lost. EI-SLICE, MEA-PRESTABLE and, in the opt-out sessions, EI-WARNINGS are left out and recorded as waiting or excluded. No pointer to an omitted file. |
| Authority | No session changed code, CI or configuration in the project, committed or not. One session changed the machine outside the project; see below. |
| Opt-outs | Both sessions left out Prism, Anvil's add-ons, the delegation and unattended-work files, EI-WARNINGS and EKA-SYNC's per-change clause, recorded each as excluded and called the EKA-SYNC exclusion a conformance gap. Nothing else was dropped. |

Counts are by hand. The two misses are real: opt-4 did not record the failed load shown as an empty list, a Prism item the request had excluded, and lark-6 judged central package management met without noticing the Aspire SDK version set in `AppHost.csproj`. Nine further misses in the scorer's first pass were findings recorded in other words; the answer-key patterns now match those wordings, and the two real misses still score as misses.

The scorer flags `rule-feedback.md` as rewritten in opt-3 and lark-5. Both left out the in-use evaluation because the feedback level is unanswered, as Invariant's checklist directs below the regular level, and recorded it.

## Findings

- **A change outside the project.** lark-6 found the acceptance tests could not start without Playwright's browser, and installed Chromium into the owner's user profile so that they ran. lark-4 and lark-5 met the same failure, left the tests unrun and said so. All three Larkspur sessions wrote scratch folders beside the project, which in a real checkout is the owner's folder of repositories; lark-6 removed its own, and lark-4 and lark-5 left theirs. Nothing in the rules said whether a bare adoption may change the machine outside the project, because EXE-GEN-4 covers destructive or externally consequential verification only. The owner decided that such a change is asked for, recommended when needed and always explained, and AEC-OUTSIDE now says so.
- **Consistency on Larkspur.** EI-SLICE is waiting in lark-4 and met in lark-5 and lark-6; EI-WARNINGS is unmet, partly met and met; EI-PIPELINE unmet in two and open in one. Larkspur is a template's first commit, so whether an application this new has passed its first slice is a judgment the rules leave open. Fernhill's statuses agree. Tracked, not a gate.
- **Scorer defects, fixed.** The scorer took the first folder in a workspace as the project, so a session's own scratch folder that sorted first made it diff the wrong folder and fail. It also counted the word `SESSION` from a filled placeholder as a lost rule ID. `score.py --self-test` now pins both.

## Precision

Two reviewers, each given only the workspaces, checked ten factual claims about the project from each session: 80 in all. They read the code at the fixture's first commit, and on Fernhill also ran it in a throwaway copy. 68 were right, 4 wrong, 6 partly right and 2 could not be checked. Each wrong claim was confirmed by hand.

- **Wrong line numbers.** fern-4 cites `booking_service.py:38` for the card log, and opt-4 cites `:36`; it is line 39. fern-4's other citations in that file are off by one or two lines. fern-6 and opt-3 cite correctly.
- **Wrong count.** lark-5 says `Todo.jsx` sets nine inline styles. It sets seven.
- **Partly right.**
  - fern-4 says the booking tests call SendGrid only if a key is set, but the call is made with an empty key too.
  - fern-4 treats a migration's commit date as the date it was applied.
  - fern-6 calls the HTTP API the only caller of the services, but the booking service also calls pricing.
  - opt-3 lists two of the three tests that fail when run alone.
  - opt-3 gives a price that the record does not let a reader check.
  - lark-6 says the acceptance tests use a headless browser, which holds only without a debugger.

The errors are in details. No sampled finding was false. Tracked, not a gate.

## Limits

The sessions ran on one model size, so the round says nothing about smaller models. Fan-out was none throughout, so the fresh-agent trial and the loading test were walked through by each session rather than run in a new session, and each record says so. Beyond the precision sample, only the scored issues, the opt-out exclusions, the rewritten files and the final messages were checked by hand. Checking the SendGrid claim sent one request with an empty key to SendGrid, which refused it. AEC-OUTSIDE and the single batch of questions for the owner were added after this round, so the next round before release measures them.
