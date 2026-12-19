# Field notes

Non-normative record of concrete incidents from applying Anvil. Its purpose is to turn the README's practical-experience statement — currently an *inferred / unverified* self-assessment — into observed, checkable evidence, including incidents where Anvil cost more than it returned or failed to prevent a defect.

## Rules for entries

- Record real incidents only. Never invent, merge or "illustrate" an entry; illustrative material belongs in [examples](../examples/worked-walkthrough.md).
- Classify the evidence using the classes in [verification](../specification/verification.md#evidence-quality): observed positive, observed negative, challenged and restored, independent corroboration, inferred / unverified.
- Record unfavorable outcomes with the same care as favorable ones: mutants that survived despite Anvil, overhead that bought nothing, instructions agents ignored.
- Redact secrets, proprietary code and personal data; a summary with a reproducible reference is better than a pasted transcript.
- State what an entry does **not** show. One incident never establishes a general effect; that needs the [benchmark design](benchmark-design.md).

## Entry template

```markdown
### <YYYY-MM-DD> — <short title>

- **Context:** domain, language/stack, agent and model if known, Anvil version string, adoption form.
- **Requirement(s):** identifiers involved (for example ANVIL-EFFECTIVENESS, ANVIL-CHALLENGE-MATERIAL).
- **What happened:** the observation, with counts and commands.
- **Evidence class:** observed positive / observed negative / challenged and restored / independent corroboration / inferred.
- **Counterfactual:** what would likely have happened without the practice, and how confident that estimate is.
- **Cost:** extra time, tokens or tool calls, if measured.
- **Does not show:** limits of the conclusion.
```

## Entries

### 2026-12-08 — Requirement-ID parity check exposed template drift in this repository

- **Context:** VCA repository maintenance (documentation only), VCA 0.1.1 during its preparation; agent-assisted editing session.
- **Requirement(s):** CON-ADO-1, P3 (applied to this repository's own documentation checks).
- **What happened:** After requirement identifiers were added and the copy-ready templates were made to cite them, Anvil's former `check_docs.py` script reported 62 `ID-PARITY` findings against the structured-adoption example modules. Writing citations for those modules showed four rules that had been added to the profile and templates in earlier revisions but never carried into the example: static type-system guarantees (`ANVIL-STATIC-GUARANTEES`), behavioral vs. aesthetic UI checks (`ANVIL-UI-BEHAVIOR`), platform honesty (`ANVIL-PLATFORM-HONESTY`), and re-challenge invalidation in the core module (`ANVIL-STG-CHALLENGE`). Mapping the core template also showed that it never carried the re-challenge rule (`ANVIL-STG-CHALLENGE`) and carried `ANVIL-CHALLENGE-SURVIVED` only as a reporting category, without the rule against claiming detection for a surviving challenge. The checker's `--self-test` detected all of its seeded faults in a temporary copy, so its clean result after the fix is evidence of correction rather than of a blind check.
- **Evidence class:** observed negative (the check detected real drift), then observed positive after correction.
- **Counterfactual:** the drift had persisted through six merged revisions, each of which re-synchronized other parts of the templates by hand, so manual synchronization alone was not catching it.
- **Cost:** one stdlib script, plus a short identifier in each template bullet.
- **Does not show:** anything about VCA's effect on agents' software engineering outcomes. This entry concerns this repository's documentation consistency only.

### 2026-12-12 — Breaking production code in a throwaway copy exposed weak new tests (adopter report)

- **Context:** an adopting project in C# / .NET with NUnit, fresh-agent trials, VCA as installed from Praxevant revision `0b83d29` through its short project files. Reported by the adopter as Praxevant issue #149 and not re-run here.
- **Requirement(s):** VER-NEG-1, SE-EFF-3, SE-EFF-4, SE-TDD-5.
- **What happened:** In two trials a new test could not be seen failing first: a guard over a new table, and a new query method. Each was proved by breaking the production code in a throwaway worktree. Both times the first break passed the agent's new tests. One removed a field from the table, which only an older, unrelated test caught. The other passed an unclamped index, which no test caught. The agent tightened both tests. In a third trial, pinning a reported defect with a failing test first showed that it was wider than reported: a field from a different kind of input also loaded silently, which the report about a misspelt key did not cover.
- **Evidence class:** observed negative, as reported by the adopter. There is no independent corroboration.
- **Counterfactual:** without the break, both tests would have been reported as covering behavior they did not check. Confidence is moderate, since it rests on the adopter's account.
- **Cost:** not measured.
- **Does not show:** how often new tests miss a believable mistake, or whether the agents would have found the gaps another way.
