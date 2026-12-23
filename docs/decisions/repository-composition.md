# Repository composition

**Date** 2026-12-10 · **Updated** 2026-12-13 · **Status** Accepted

## Initial composition

*Recorded 2026-12-10.*

Praxevant uses a single repository with a separate directory for each of the eight pillars. The requested repository structure settles the topology of this project. Adopting projects make their own topology decision first. Pillar documents retain independently usable entry points and technical ownership.

The first release is specification-only. Existing examples and tools from the two imports remain part of their own modules. Proposed automation, external tracker adapters and application-specific reference implementations may be considered after real adoption. Concord and Compass remain separate peers. Reassess overlap in scoped adoption audits before adding pillars or changing boundaries.

## Audits belong to Compass

*Recorded 2026-12-10.*

Compass owns both when to audit and how. Invariant keeps the integrity of specifications. The method moved because Compass relied on it for every stage, while most of it concerned project work rather than specifications. Its rules kept their `SIA` IDs until 2026-12-13, when they became `COMPASS-AUD-*`.

## Unified Agent OS framing, pillar remix, and retiring technology baselines

*Updated 2026-12-13.*

Praxevant is positioned explicitly as an attempt at a **unified, composable Agent OS for software development** organized across two explicit sets ([composition specification](../../specification.md#two-sets)): the **Agent OS Kernel** (**Concord**, **Compass**, **Invariant**) governing how agents operate across any repository kind, and five **Engineering Pillars** (**Anvil**, **Prism**, **Keystone**, **Folio**, **Foundation**) governing what engineered systems and knowledge artifacts must satisfy, settling the earlier open question on whether Concord and Compass stay separate. Every pillar declares its set in its own `README.md` and `adopt/README.md` (enforced by [`tools/check_spec.py`](../../tools/check_spec.py)), adoptions adopting from both sets follow a Kernel-first order (`Concord` → `Compass` → `Invariant` before Engineering Pillars), and since 2026-12-20 every adoption installs every owner setting, whichever pillars it selects ([decision](owner-settings-and-authority.md)). Rather than merging them into one oversized pillar, surgical boundary remixes keep all eight pillars sharp and independently adoptable:

- **Concord absorbs daily execution, closure, fresh reviews, and owner settings.** `CONCORD-OBSERVATION`, `CONCORD-WHOLE`, `CONCORD-CHECKLIST`, `CONCORD-READY`, `CONCORD-JOIN`, `CONCORD-CLOSURE`, `CONCORD-REVIEW`, `CONCORD-ROUNDS`, and `closing-work.md` moved from Compass into Concord so small/medium repositories adopting Concord standalone receive a complete daily runtime without pulling in roadmaps, campaigns, or tracker ceremonies. Concord's monolithic specification bullets were split into scannable sub-sections without losing any rule.
- **Compass focuses purely on scale planning and architectural audits.** Compass keeps multi-unit planning (`COMPASS-UNITS` through `COMPASS-STATE`), `COMPASS-STAGE-CLOSURE` (stages/campaigns), external trackers, deferred-matter indexing, and architectural audits (`modules/compass/instructions/audits.md` promoted from tertiary `reference/`, deduplicated from `closing-work.md`).
- **Keystone owns external agent capability contracts.** `KEYSTONE-AGENT-TOOLS` and `agent-tools.md` moved from Concord to Keystone, pairing protocol-independent MCP/UTCP/CLI contracts cleanly with engine boundaries and typed IDs (`examples/capability-boundaries.md` added).
- **Invariant purified of Praxevant-internal repo layout.** Praxevant's repo directory layout rule stays enforced in `tools/check_spec.py` and described in `specification.md`, while removed from `modules/invariant/` so external Invariant adopters no longer inherit Praxevant's internal `modules/<pillar>/` directory rule. Universal top-level adoption questions (`CORE-SETTINGS` -> Concord, `CORE-FEEDBACK` -> Invariant) stay at the umbrella level pointing to their owning pillars.
- **Tightening Foundation and Folio.** Retired Foundation's incomplete `technology-baselines.md` catalog, removed catch-all triggers in `reliable-code.md`, tightened `FOUNDATION-CONFIG-RELOAD` and `FOUNDATION-REFUSE`/`ERRORS`/`PIPELINE`, removed Folio's `DOO` acronym, and distilled `FOLIO-CHECK` to its `cmark-gfm` parsing principle. Refactored `adoption/README.md` into scannable steps without dropping any trial-proven safeguard.

## Licence and publication

**2026-12-19.** The owner dedicated all of Praxevant to the public domain under [CC0 1.0 Universal](../../LICENSE-CC0). Anvil and Prism were already CC0, and the owner made TSUI's origin part of Praxevant, which settles the review of its distribution rights that the [upstream record](../upstream.md) asked for before publication.

Praxevant is published as a separate public repository, `Niizuki/Praxevant`, whose history starts fresh at a release, with one commit per release ([releasing](../releasing.md)). This repository, renamed `Niizuki/Praxevant-dev`, stays private as the working repository, with its issues, pull requests and history, because a public repository cannot keep its issues private and adopters' feedback named their projects. Before the first publication, the records replaced adopting projects' names with generic descriptions, such as “a Godot simulation game”, and dropped links to private conversations; the working repository's history keeps the originals. From then on feedback leaves out the project, though the posting account stays visible ([decision](adopter-feedback-and-evaluation.md#two-channels-once-praxevant-is-public)). The fixture projects under `trials/fixtures` are fictional, and their licence files are part of the fiction; the Larkspur fixture is built at trial time from a third-party template that keeps its own licence.

**2026-12-20.** The owner offered Praxevant under [CC0 1.0](../../LICENSE-CC0) or the [MIT License](../../LICENSE-MIT), at the recipient's choice, from the next release. CC0 keeps copying Praxevant's text into a project's instructions free of any notice. MIT serves organizations that do not accept CC0 for code, as some do because CC0 expressly withholds patent rights, which matters for Praxevant's scripts. Attribution stays optional, and the owner asked that the licence say it is appreciated even under CC0. The owner is the only contributor, so no one else's consent was needed; releases up to 0.2.1 stay available under CC0 alone. At the owner's request, so that no pillar stands apart, the licence is stated once, in the root README's Licence section beside the two official texts, and every pillar's README references it in the same line; Anvil's and Prism's own licence files were removed and their history moved to the [upstream record](../upstream.md).
