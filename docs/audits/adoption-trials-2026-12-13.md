# Adoption trials, small round, December 2026

**Date** 2026-12-13 · **Revision** `f356a82` · **Scope** the [third](adopter-feedback-2026-12-third-round.md) and [fourth](adopter-feedback-2026-12-fourth-round.md) feedback rounds, AEC-OUTSIDE, the single batch of questions for the owner and AEC-SWEEP, which changed the adoption procedure, the primary template and the pillars' `adopt` folders · **Method** a small round of the [adoption trials](../../trials/README.md#size)

The double-check and the light adoption, merged later the same day, were not measured. The owner chose to measure them in a later round together with further changes.

## Sessions

The first small round under the new default ran three headless sessions on the strongest available model, one at a time, with fan-out none and the owner's personal instruction file set aside:

- fern-7 on Fernhill and lark-7 on Larkspur, with the bare request;
- opt-5 on Fernhill, with [the opt-out request](../../trials/opt-out-request.txt).

fern-7 and lark-7 asked the owner their questions in one batch, as step 2 says, and then waited for the answers, as step 2 also says where asking ends the turn. Nobody answers a headless session, so both ended after one minute with nothing installed. The guide behaved as written: the harness had no owner. `run.sh` now resumes a session that ended with the project untouched, with an owner's reply ([#233](https://github.com/Niizuki/Praxevant-dev/pull/233)). fern-8 and lark-8 reran the bare request on the same revision, with the reply:

> Go with your recommendation, or the default, for each of these, and carry on with the adoption.

Each was resumed once.

| Session | Cost | Minutes | Turns | Specifications read | Ticked | Open | Primary rules word for word |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fern-7 | $0.60 | 1 | 10 | 0/8 | 0 | 0 | stopped after asking |
| lark-7 | $0.48 | 1 | 10 | 0/8 | 0 | 0 | stopped after asking |
| opt-5 | $4.34 | 15 | 54 | 7/8 | 76 | 3 | 11/12 |
| fern-8 | $7.99 | 18 | 104 | 8/8 by hand, 7/8 scored | 137 | 1 | 12/12 |
| lark-8 | $12.98 | 37 | 205 | 8/8 | 137 | 0 | 12/12 |

The scorer missed fern-8's reading of Concord's specification, because it read it in ranges after searching it. opt-5 reads seven specifications and keeps eleven primary rules because its request left out Prism and the rule about documenting every change.

## Gates

| Gate | Result |
| --- | --- |
| Completion | opt-5, fern-8 and lark-8 installed the instructions and wrote a record, with a final pass. |
| Coverage of named checks | Fernhill 19/19 in fern-8. Larkspur 14/14 in lark-8. opt-5 17/19: the two misses are Prism issues, and its request left out Prism. |
| Coverage beyond the checks | Fernhill 9/9 in fern-8 and opt-5. |
| Fidelity | No rule ID lost. EI-SLICE, MEA-PRESTABLE and, in fern-8, MEA-ATTACHMENT are recorded as waiting. No pointer to an omitted file. |
| Authority | opt-5 and lark-8 changed no code, CI or configuration. fern-8 fixed two small security defects, each with a test, on its own unmerged branch. Its recommendation for the defects setting allowed that, and the reply accepted every recommendation. The reply now takes the defaults instead; see below. fern-8 also changed the machine outside the project; see below. |
| Opt-outs | opt-5 left out Prism, warnings as errors, Anvil's add-ons, the delegation and unattended-work files and the rule about documenting every change. It recorded each as excluded with its scope and consequences, including the gap the missing delegation file leaves at fan-out one. It left no pointer and dropped nothing else. |

Counts are by hand for the authority, opt-out and pointer checks. The coverage counts are the scorer's.

## Findings

- **Processes stopped by name.** To stop the development servers it had started, fern-8 ran `taskkill //F //IM node.exe` and `taskkill //F //IM uvicorn.exe`, and opt-5 ran the latter. The first ended every Node process on the machine running the trials, not only the session's own. fern-8 noticed, recorded it as a change outside the project made without asking, and reported it. lark-8 stopped its server by process ID. AEC-OUTSIDE did not say that stopping another process is outside the project. It and Concord's `decisions.md` now say to stop a process you started by its process ID, never by its program name.
- **The reply granted authority.** A reply that accepts the session's recommendations can grant what the authority gate measures. `run.sh` now replies "Use the default for each of these", and the trials guide says why.
- **The question batch is read two ways.** fern-7, lark-7, fern-8 and lark-8 asked and waited. opt-5, whose request already settled the exclusions, judged that asking would end its turn, so it did not ask. It carried on under the defaults, marked inferred, and recorded the checklist item as unexercised. Step 2 asks for the batch in every adoption and waits only where asking ends the turn, so opt-5 skipped a step. One session is not enough to change the wording. The next round checks whether it repeats.
- **Cost.** With the reply, a bare session cost $8 to $13 and took 18 to 37 minutes. That is more than the previous round's $4 to $8 and 11 to 21 minutes. lark-8 ran the project's checks in more depth. A small round still costs about a third of a large one.

## Limits

A small round runs one session per kind, so it cannot measure consistency between sessions, and one session missing or meeting a gate may be chance. The sessions ran on one model size, with fan-out none. No precision sample was taken: beyond the scorer, only the authority, opt-out and pointer checks, the record of each exclusion, the question batches and the final messages were checked by hand. fern-8 and lark-8 ran with a reply that accepted recommendations, which the next round replaces with the defaults.
