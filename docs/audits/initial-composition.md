# Initial composition review

**Reviewed** 2026-12-10 · **Scope** Praxevant 0.1.0, eight pillar directories, root adoption instructions, upstream imports and working identity.

This was a bounded repository and specification review performed during integration. Evidence covers written rules, navigation, examples, preserved upstream content and the imported Blazor sample. No independent adoption of the new pillars in another software project was performed.

## Decision coverage

| Conversation | Implementation |
| --- | --- |
| Unified Bootstrapper Proposal | [Composition](../../specification.md) and [adoption](../../adoption/README.md), [Keystone](../../modules/keystone/README.md), [Compass](../../modules/compass/README.md), [Folio](../../modules/folio/README.md), [Concord](../../modules/concord/README.md), and [Foundation](../../modules/foundation/README.md) with its [configuration rules](../../modules/foundation/configuration.md) |
| Design Meta Pillar | [Invariant](../../modules/invariant/README.md) and [audit method](../../modules/compass/audits.md), [adoption classes](../../specification.md#adoption-classes), [technology selection](../../modules/foundation/technology-selection.md), dated stack baselines (retired 2026-12-13), and [topology choice](../decisions/repository-composition.md) |
| Name brainstorming for Vermilith | [Working names](../decisions/working-identity.md) and [vector emblems](../../identity/README.md) |

## Evidence

- The Git trees for all 26 VCA files and 73 TSUI files in the import commit match the source trees. Source revisions and local integration changes are separate in history.
- The VCA documentation checker and its 12 seeded fault controls cover the imported documentation and continue to run after the Praxevant integration changes.
- Repository-level verification checked 77 Markdown files for relative links and headings, verified the eight pillar entry points and parsed nine normalized SVG assets.

- Prism built with zero warnings and errors using .NET SDK 10.0.401 and the existing offline package cache. VSTest could not connect to its test host in this workspace. The same test assembly ran through xUnit in-process and passed all 40 tests. Its production-mode test fixture uses ephemeral Data Protection. The sandbox still reports a background key-ring storage error during startup.

## Findings and disposition

- Technology selection and operational rules live in Foundation. MEA owns engine design and boundaries, EKA owns knowledge placement, SDP owns planning and closure, AEC owns authority, and SIA owns verification of specification fidelity and audit methodology.
- Standalone scope and external publication are distinct. Track the first real project adoption as evidence of instructional fidelity before asserting broader conformance. Publication and selection of licensing terms for new material remain owner decisions.
- The next audit is due after the first real adoption, material changes to pillar scope, or significant revisions to the upstream imports. Review only impacted areas initially and expand the scope if integration evidence warrants it.
