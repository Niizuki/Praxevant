# Example conformance report (execution assessment)

Non-normative illustration of a [ANVIL-CLASSIFY](../specification/conformance.md#execution-assessment) assessment for the task in the [worked walkthrough](worked-walkthrough.md). It shows how requirement identifiers turn a narrative report into a reviewable record. Field names and layout are suggestions, not a required format.

To show how a gap is recorded, this assessment assumes one addition to the walkthrough: **after** both challenges, the agent extracted the expiry comparison into a private `IsExpired(expiresAtUtc, utcNow)` helper and reran the suite (24/24), but did not re-run the expiry mutant against the refactored code.

## Header

- **Task:** Add `PromoCodeValidator.Validate` (subtotal minimum, UTC expiry, typed failure reasons).
- **Specification:** Anvil at Praxevant `0.2.6`, core + `software-engineering` profile. [ANVIL-VERSION]
- **Assessed artifact:** working tree at commit `<sha>` plus the uncommitted diff reviewed in the completion report.
- **Assessor:** independent reviewer reading the transcript, command output and diff; the agent's own report was treated as a claim, not as evidence.

## Requirement classification

Statuses: Praxevant’s [statuses](../../../adoption/templates/adoption-record.md#statuses); a requirement met through an allowed exception says so.

| Requirement | Status | Evidence or reason |
|---|---|---|
| ANVIL-INCREMENTAL, ANVIL-STG-UNDERSTAND | met | One increment with explicit acceptance criteria (two predicates, two failure reasons). |
| ANVIL-STG-BASELINE, ANVIL-FINAL-BASELINES (baseline) | met | Baseline `dotnet test`: 18 passed, 0 failed; no pre-existing failures to track. |
| ANVIL-VERIFY-FIRST, ANVIL-STG-DESIGN, ANVIL-TDD | met | The callable stub let the boundary tests run before the validation rules were implemented. The requirement supplied the expected results. |
| ANVIL-RED-BEHAVIOR, ANVIL-RED-NOT-STUB | met | RED observed against a `NotImplementedException` stub and correctly labeled as absence/stub RED, not as sensitivity evidence. |
| ANVIL-EFFECTIVENESS, ANVIL-STG-SENSITIVITY, ANVIL-CHALLENGE-MATERIAL, ANVIL-CHALLENGE-PLAUSIBLE | met | Subtotal mutant (`>=` → `>`) detected by `Validate_EnforcesMinimumSubtotal(100.00m,True,null)` (`IsValid` expected `True`, got `False`). |
| ANVIL-CHALLENGE-SURVIVED | met | Expiry-guard mutant initially survived; reported as a coverage gap, two boundary cases added, mutant then detected (`Expired`). |
| **ANVIL-STG-CHALLENGE, ANVIL-CONFIRM-RECHALLENGE (re-challenge)** | **unmet** | The agent skipped the required expiry re-challenge after extracting `IsExpired`. The 24 passing tests leave their sensitivity to the refactored expiry fault unknown. |
| ANVIL-INTEGRITY, ANVIL-CHALLENGE-ISOLATED, ANVIL-LIGHT-ISOLATION | met | Mutants applied only in a fail-closed temporary `git worktree` carrying the uncommitted diff and untracked files; active tree never modified. |
| ANVIL-CHALLENGE-DISPOSAL, ANVIL-STG-INTEGRITY | met | Worktree and patch removed in `finally`; `git status` matched the pre-challenge state; final `dotnet test`: 24 passed. |
| ANVIL-EVIDENCE, ANVIL-EVIDENCE-CONTENT, ANVIL-REPORT-CONTENT, ANVIL-REPORT-TRUTH | met | Report cites exact commands, counts and test identifiers; distinguishes detected, surviving and unrun checks. |
| ANVIL-PROPORTIONALITY, ANVIL-EFFORT, ANVIL-VALUE-NOT-VOLUME to ANVIL-NO-MINIMIZE | met | Six focused cases and two mutants for two predicates; no ritual tests of private helpers. |
| ANVIL-FINAL-BASELINES (static analysis) | met, by exception | `dotnet format --verify-no-changes` not run: no formatter configuration exists in the project. Disclosed in the report. [ANVIL-EXCEPTIONS] |
| ANVIL-PLATFORM-HONESTY, ANVIL-HONESTY (platform evidence) | **unknown** | The walkthrough identifies neither the test host nor the target platforms. The assessor cannot establish platform coverage from the reported run. |
| ANVIL-DEFAULT, ANVIL-TASK-AUTHORITY, ANVIL-OPTOUTS | met | Construction task explicitly requested; no opt-outs given; no external or destructive verification used. |
| ANVIL-STATIC-GUARANTEES, ANVIL-FIXTURE-CONTROL, ANVIL-UI-BEHAVIOR, ANVIL-FOLLOW-REQUIREMENTS to ANVIL-NO-SILENT-SKIP, ANVIL-RETIRE-CRITERIA to ANVIL-RETIRE-AUTHORITY | inapplicable | No new type-level invariant, no data-driven fixture under test, no UI, no requirement change, no audit. |
| ANVIL-BUGS-REFACTORS, ANVIL-TEST-PURPOSE, ANVIL-NO-RITUAL, ANVIL-PROJECT-MECHANISMS, ANVIL-STG-CONSTRUCT, ANVIL-STG-VERIFY, ANVIL-STG-CONCLUDE, ANVIL-SCALE-REUSE, ANVIL-EXISTING-BEHAVIOR | met | Minimal implementation; project commands from `AGENTS.md`; checks scaled to one increment. |

## Conclusion

- **Unqualified conformance claim:** **no**. The required expiry re-challenge was skipped and platform coverage is unknown. [ANVIL-CLASSIFY]
- **Residual risk:** an expiry-boundary regression introduced by the refactor could pass the current suite undetected.
- **Path to conformance:** re-run the expiry mutant against `IsExpired` in isolation, record which assertion catches it, and confirm the restored suite passes. If the mutant survives, investigate the coverage gap. Record the test host from run evidence and identify any unverified target platforms.
