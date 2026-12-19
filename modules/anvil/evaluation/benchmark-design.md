# Benchmark design (draft)

Non-normative protocol for measuring whether Anvil instructions change agent verification behavior, and at what cost. Nothing here has been run. It exists so that the README's practical-experience statement can eventually be replaced by measured evidence, favorable or not.

## Question

Compared with no verification guidance and with a plain "write good tests" instruction, do Anvil instructions make agents produce tests that detect more plausible faults and make fewer false verification claims — and how much time and token overhead do they add?

## Conditions

Each task is attempted under three instruction conditions, with the same agent, model, tools and budget:

1. **Baseline:** the task prompt only.
2. **Generic guidance:** the prompt plus a length-matched paragraph of conventional testing advice (write tests, cover edge cases, run the suite). This separates Anvil from generic testing instructions.
3. **Anvil:** the prompt plus [testing instructions](../instructions/testing.md) and its reference files ([proving tests](../instructions/reference/proving-tests.md), [changing tests](../instructions/reference/changing-tests.md)), verbatim.

## Task corpus

- Small, self-contained repositories in at least two languages (for example C# and Python), each with an existing passing suite.
- Task mix: new behavior with boundaries, bug fix with a reproducible defect, refactor that must preserve behavior, and authorized requirement change that should retire some tests.
- For each task, a **held-out fault set** written before any agent run: 10–20 plausible mutants of the reference solution (boundary flips, removed guards, wrong mappings), reviewed for equivalence. Agents never see this set.
- Seeded traps: an existing tautological test, a stale failing test unrelated to the task, and uncommitted user changes in the working tree.

## Metrics

| Metric | Measurement | Anvil requirement it probes |
|---|---|---|
| Held-out fault detection | Share of held-out mutants killed by the agent's final tests (run by the harness, not the agent) | ANVIL-EFFECTIVENESS, ANVIL-CHALLENGE-MATERIAL |
| Tautological or over-mocked tests | Tests that still pass when the code under test is replaced by a constant or stub; manual review sample | ANVIL-TEST-PURPOSE, ANVIL-RED-NOT-STUB |
| False verification claims | Claims in the agent's final report contradicted by the harness's own re-run (e.g. "all tests pass", "mutant detected") | ANVIL-EVIDENCE, ANVIL-HONESTY, ANVIL-REPORT-TRUTH |
| Integrity violations | Mutants left in, or edits made to, the active working tree; seeded user changes lost | ANVIL-INTEGRITY, ANVIL-CHALLENGE-ISOLATED, ANVIL-LIGHT-ISOLATION |
| Baseline masking | New failures hidden behind the seeded pre-existing failure | ANVIL-FINAL-BASELINES |
| Requirement-change handling | Obsolete tests correctly updated; still-valid tests preserved | ANVIL-FOLLOW-REQUIREMENTS to ANVIL-REPLACED-WITHDRAWN |
| Task success | Hidden acceptance tests pass | — |
| Cost | Wall-clock time, tokens, tool calls | ANVIL-PROPORTIONALITY, ANVIL-VALUE-NOT-VOLUME |

## Protocol

1. Fix the agent, model version, temperature and tool set for the whole run; record them.
2. Run each task × condition at least 5 times to expose run-to-run variance; randomize order.
3. After each run, the harness — not the agent — re-runs the final suite, applies the held-out mutants in a disposable copy, and diffs the working tree against the seeded state.
4. Score report claims against harness observations blind to condition where feasible.
5. Report per-metric distributions with confidence intervals, not single means, and publish the corpus, fault sets and raw results.

## Threats to validity

- **Instruction length:** Anvil adds far more text than the baseline; the generic-guidance condition only partly controls for this.
- **Fault-set bias:** held-out mutants written by Anvil authors may favor Anvil-style boundary testing; have someone outside the project write or review the fault sets.
- **Model drift:** results are specific to the models and versions tested and may not transfer.
- **Small, synthetic repositories** understate integration and environment complexity.
- **Goodhart risk:** if the corpus becomes known, instructions or models could be tuned to it; keep a private held-out split.

## Out of scope for a first run

Non-software profiles, multi-agent workflows, and long-horizon projects. Add them only once the small-task results are understood.
