# Anvil

![Anvil](../../identity/anvil.svg)

**Verified Construction Architecture** is a Praxevant [**Engineering Pillar**](../../specification.md#two-sets). It defines disciplined, evidence-driven construction by autonomous and assisted agents. It can be adopted independently.

**Version 0.1.6-draft · Open specification · Model-agnostic**

Anvil’s central principle is that an agent should establish not only whether a result passes verification, but also whether that verification can detect meaningful errors.

Anvil makes good engineering practice the default, with transparent, proportionate exceptions. It does not claim that a verified result is necessarily correct. It makes the grounds for confidence explicit, challengeable and auditable.

## Adopt Anvil

Point an agent at Praxevant (or this pillar) and the target repository. For an authorized adoption task, the agent reads the specification, inspects the target project’s existing instructions and verification tools, and integrates the directives in [instructions](instructions/testing.md) into the project’s instructions following [the adoption guide](adopt/README.md). If the user requests only a review, explanation or evaluation, do not modify anything.

Projects with stricter parity, authority-boundary, architectural-graph, bounded-review, multi-platform or interactive-testing needs can opt in to prewritten blocks in [optional add-ons](adopt/optional-addons.md).

## Specification

1. [Principles and terminology](specification/principles.md)
2. [Execution lifecycle](specification/execution.md)
3. [Verification and evidence](specification/verification.md)
4. [Proportionality and exceptions](specification/exceptions.md)
5. [Conformance](specification/conformance.md)
6. [Software engineering profile](profiles/software-engineering.md)

The specification is authoritative. Project instruction files translate it concisely for daily use; every normative statement carries a stable identifier (`ANVIL-*`), and installed files cite the identifiers they translate so conformance reviews remain traceable.

## Examples

- [Worked walkthrough](examples/worked-walkthrough.md) — concrete C# / `.NET` increment illustrating meaningful vs. weak RED, targeted mutation in fail-closed isolation, and a concise completion report.
- [Example conformance report](examples/conformance-report.md) — execution assessment of the walkthrough task, classifying each applicable requirement identifier.

## Practical experience, costs and limitations

Anvil formalizes practices that have produced very positive results in our own AI-assisted software engineering work. In our experience with these practices, we have not encountered systematic failures attributable to the approach. In Anvil’s own evidence terms this is an *inferred / unverified* self-assessment, not a controlled study or independent benchmark. Concrete incidents are recorded, with their evidence class, in [field notes](evaluation/field-notes.md), and a protocol for measuring Anvil’s effect is drafted in the [benchmark design](evaluation/benchmark-design.md).

The principal direct costs are additional execution time and token consumption from incremental checks, negative controls, and targeted mutation testing. Anvil addresses this through evidence-based proportionality — selecting checks for distinct evidentiary value and avoiding redundant ceremony without sacrificing material assurance. Authorized requirement changes and guarded audit-based test retirement are handled explicitly in the [software engineering profile](profiles/software-engineering.md); see [proportionality and exceptions](specification/exceptions.md) for the full normative rules. Any savings from avoided rework are context-dependent.

Anvil does not guarantee correctness, absence of defects, or reliable adherence to the specification. Agents may misunderstand requirements, omit steps, produce inadequate verification, or misinterpret evidence. Even faithful execution cannot establish correctness beyond the scope and quality of the available verification. Anvil is intended to improve reliability and make the basis for confidence more explicit, not to eliminate the possibility of failure or replace appropriate independent review.

## Scope

Anvil is currently documentation only. There is no runtime, dependency, agent plugin, executable enforcement mechanism or planned requirement to build one. Repository link and identifier checks live in Praxevant’s [specification checker](../../tools/check_spec.py). See [LICENSE.md](LICENSE.md) for licensing and Praxevant’s [change history](../../CHANGELOG.md) for version history.
