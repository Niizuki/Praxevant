# Execution lifecycle

Status: normative.

For each meaningful increment, apply the following lifecycle, adapting check mechanisms to the domain. Stages may be combined when their distinct evidentiary purpose is preserved.

1. **ANVIL-STG-UNDERSTAND — Understand.** Identify requested behavior, constraints, assumptions, acceptance criteria and relevant risks. Resolve material uncertainty or state it explicitly.
2. **ANVIL-STG-BASELINE — Establish baseline.** Inspect relevant existing state, preserve unrelated work and identify pre-existing failures. Run appropriate baseline checks when feasible.
3. **ANVIL-STG-DESIGN — Design verification.** Identify checks and their expected success and failure conditions independently of the proposed solution where practical.
4. **ANVIL-STG-SENSITIVITY — Establish sensitivity.** Demonstrate that a check detects absent or incorrect behavior, using an appropriate negative control when feasible. A failure unrelated to the intended condition is not sufficient.
5. **ANVIL-STG-CONSTRUCT — Construct.** Implement the smallest coherent increment satisfying the expected outcome. Keep verification and production changes aligned with current authorized acceptance criteria. Revise superseded checks when requirements legitimately change; preserve checks for unaffected expectations. Do not redefine correctness merely to accommodate implementation.
6. **ANVIL-STG-VERIFY — Verify.** Execute relevant checks and inspect their actual results. Investigate unexpected failures rather than hiding or reclassifying them.
7. **ANVIL-STG-CHALLENGE — Challenge.** For material new or changed verification, use a targeted plausible counterexample or defect when safe and valuable. Earlier negative controls MAY satisfy this stage when they establish equivalent effectiveness; redundant challenges are not required. If subsequent edits or refactoring alter the verified behavior or weaken checks, prior challenge evidence is invalidated and MUST be re-established rather than reused.
8. **ANVIL-STG-INTEGRITY — Confirm integrity.** Discard temporary challenge state, confirm the intended original artifact remains intact, and rerun relevant checks on the final state. Report any unresolved cleanup or integrity concern.
9. **ANVIL-STG-CONCLUDE — Continue or conclude.** Repeat for remaining increments and perform appropriate cross-increment checks. Report evidence, limitations and remaining risks.

**ANVIL-REPORT-TRUTH — Truthful stage reporting.** Agents MUST NOT report completion of verification stages that were skipped or unsuccessful. A construction task MAY still be delivered with explicitly disclosed limitations when permitted by the user; unresolved material failures MUST NOT be concealed.

**ANVIL-SCALE-REUSE — Scaled checks and reuse.** Use focused checks at increment boundaries and broader checks where integration risk warrants them. Combine equivalent verification stages and reuse still-valid evidence rather than repeating work for ceremony; follow [proportionality rules](exceptions.md).

**ANVIL-EXISTING-BEHAVIOR — Existing behavior.** For existing behavior, a check may already pass at baseline. In that case, an appropriate controlled negative case can demonstrate sensitivity without requiring an artificial initial failing production state.

**ANVIL-TASK-AUTHORITY — Task authority.** A review-only task does not authorize implementation. A construction task does not automatically authorize destructive or externally consequential verification.
