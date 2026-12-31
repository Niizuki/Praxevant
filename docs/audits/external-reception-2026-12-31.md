# External reception: what the first public comments point to

**Date** 2026-12-31 · **Issue** #404 · **Revision** `8b91358` and the twelfth round · **Method** desk review by one agent: the issue's paraphrases checked against the README, the decisions, the trials and the in-use evaluations, and three web searches · **Not done** the discussion itself was not read, since it needs a login; the two competing projects were not installed or read in source; no comparative trial was run

**Answer in short.** Most objections concern how Praxevant is presented or are already answered in the text. One is serious and open: nothing measured so far shows that a project works better with Praxevant than without it. Independent research makes that question sharper. A comparative trial comes before any larger redesign.

| Point | Finding | Recommendation |
| --- | --- | --- |
| **Evidence of value** | **Confirmed gap.** Adoption trials show faithful installation, and in-use evaluations show rules catching defects, but always without a comparison. A study of repository instruction files across several agents and models ([Gloaguen and others, 2026](https://arxiv.org/abs/2602.11988), known here from its abstract and search summaries) reports that they did not improve task success and raised cost by over 20%, and advises stating only minimal requirements. It measured isolated tasks, not decay over many changes, which is what the owner expects Praxevant to help with. | Run the comparison below. Until then, claim no better outcomes. The README claims none today. |
| **Instruction cost** | **Partly confirmed.** The main file costs every session and every delegate about 4,000 tokens. The commonest misreading is that a session reads everything; it reads the main file and the guides its task needs. | This round stops the main file growing and trims the guides. Report what sessions really load in each in-use evaluation. |
| **Native skills as an output** | **Open, with new evidence.** Pillars as skills were [declined](../decisions/adoption-workflow-and-alignment.md#one-skill-for-installing-and-updating-none-for-the-pillars), leaving skills that only point to task guides as an option if agents again fail to open them. After compactions they do. | First see whether `INVARIANT-RELOAD` and the proposed compaction hook suffice. If the next two evaluations still show misses, try pointer skills on one project. |
| **Differentiation** | **Positioning.** Instructions kept in a repository are native to most agents, so “a skill that lives in your repository” describes the delivery and not the value. What is distinct is the content, the owner settings and decision zones, fitting to an existing project without losing its rules, and updates that keep local text. | Owner's choice of wording: lead with those, and describe the delivery second. |
| **README length** | **Partly confirmed.** The loading model stands after the installation steps, below where a skimming reader stops. | Move one sentence on it, and a small before-and-after example, above *Try it*. A front-page change is the owner's. |
| **Superpowers** | **Overlaps in method:** test first, plans, fresh subagents per task, review. It ships as skills with a start-up hook and applies one workflow to every project. It is not described as holding a project's own settings, authority or records. | Complementary in part. Include it as an arm of the trial. |
| **Ponytail** | **A different aim:** the smallest correct change. Its reported savings come from its own small benchmark. | Useful as a check on over-building, which Praxevant covers only by *Stay within the task*. Include it as an arm if the budget allows. |
| **Rules that better models no longer need** | **Confirmed gap.** Rules are added on evidence and none has a way to leave on evidence. | In the trial, run one arm with only the project's facts, settings and zones. A rule whose absence changes nothing twice becomes a candidate to narrow, decided by the owner. |
| **Adopting only parts** | **Already covered** by light adoption, single pillars, and recorded exclusions. | None. |
| **Governance suggestions** | **Already covered** since 0.2.5: three zones, the *never* list, exceptions that end, the length limit, rule changes by proposal, and keeping seen, inferred and recalled apart. | None. |

## Proposed comparison

The same repository and the same sequence of about 30 requests, in independent sessions, for each arm: no instructions; short instructions written by the agent itself; Praxevant; Praxevant reduced to facts, settings and zones; and one competing methodology. Some requests extend earlier work and some expected extensions never come, so that both decay and speculative design cost something. Score hidden acceptance tests, regressions, boundary violations, duplicated responsibility, unasked changes, tokens and time against criteria fixed beforehand, by a reader who does not know the arm. Report adoption cost apart from running cost.

One sequence is 30 sessions, so five arms are 150 sessions for each repetition. That is a cost only the owner can approve. A pilot of three arms and ten requests, 30 sessions, would show whether the scoring separates the arms at all, and is the recommended start.

## Open

- **For the owner:** whether to run the pilot, and whether to change the README's framing.
- **Not established:** how the competing projects behave in use, and anything said only in the unread part of the discussion.
