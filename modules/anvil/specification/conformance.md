# Conformance

Status: normative.

Anvil conformance is scoped to a specific adoption or execution and a declared specification version and profile. It is not a certification of a model or proof of artifact correctness.

## Version identification

**ANVIL-VERSION — Exact version strings.** A conformance claim, adopted instruction set or execution assessment MUST name the exact specification version string it was assessed against (for example `0.1.5-draft`). Each published version string identifies one fixed text: any change to normative text — a new, removed or reworded requirement, or a changed requirement identifier — MUST be released under a new version string, and an existing version string MUST NOT be reused for different normative text. During the draft series (`0.x.y-draft`), clarifications that do not change what an agent must do increment the patch component; changes to obligations increment at least the patch component and are recorded in the changelog. Editorial fixes that leave normative meaning unchanged (typos, broken links, formatting) do not require a new version.

## Instruction adoption

**ANVIL-INSTRUCTIONS — Conforming instruction sets.** An instruction set conforms to an Anvil version when it preserves the mandatory core requirements and any declared profile requirements, identifies applicable project mechanisms and exception handling, and does not conflict with Anvil's authorization or integrity boundaries. Any modular instruction files MUST be referenced through mechanisms the agent actually supports, and adopted instructions MUST NOT claim mechanical enforcement. Instruction adoption is not evidence that an agent subsequently followed those instructions. Adopted instructions SHOULD cite the requirement identifiers they translate where this does not impair readability, because citations make omissions reviewable.

## Execution assessment

**ANVIL-CLASSIFY — Classified requirements.** For an assessed task, record the applicable requirements by identifier and classify each as met, justified exception, not applicable, unmet, or unknown. A justified exception is permitted only where the specification allows it and the reason and residual uncertainty are disclosed. Unknown or unmet mandatory requirements MUST NOT be described as met. An unqualified execution-conformance claim requires evidence for all applicable mandatory requirements, including valid exception handling. See the [example conformance report](../examples/conformance-report.md).

## Enforcement modes

**ANVIL-NO-ENFORCEMENT — No implied enforcement.** Anvil can be adopted through instructions today. Orchestration-level gates and environment-level enforcement are possible future adoption mechanisms; neither is required for the 0.1 draft series. Instruction-only adoption MUST NOT be represented as mechanically enforced compliance.

## Review checklist

- [ ] Scope, exact version string and profile identified.
- [ ] Expectations and meaningful increments defined.
- [ ] Relevant baseline established or limitations recorded.
- [ ] Positive and meaningful negative evidence collected where applicable.
- [ ] Challenge isolation and final integrity established where applicable.
- [ ] Verification selected for meaningful evidence, not minimized for count, time or tokens; material evidence preserved.
- [ ] Checks and tests aligned with authorized requirement changes; obsolete expectations removed or revised, new expectations verified, and still-valid coverage preserved.
- [ ] Any audit-driven check or test retirement authorized, justified by obsolescence or verified equivalent coverage, documented and regression-checked.
- [ ] Exceptions, failures and remaining uncertainty disclosed, citing affected requirement identifiers.
- [ ] Claims supported by actual evidence.

This checklist is a review aid, not a standalone substitute for the normative text.
