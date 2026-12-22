# Folio

![Folio](../../identity/folio.svg)

**Engineering Knowledge Architecture** is a Praxevant [**Engineering Pillar**](../../specification.md#two-sets). It makes a system understandable from the shape of its repository and keeps engineering knowledge current and discoverable.

## Foundational · Locate authoritative knowledge

- **FOLIO-RECORD** Preserve intent, business meaning, constraints, architecture, public and material private contracts, rationale and operational knowledge where future readers can find them. Document API guarantees, use, errors and integration examples. Prefer machine-readable contracts where standard and accompany them with human-facing integration guidance.
- **FOLIO-SYNC** Assess affected repository documentation as part of implementation. Update changed contracts, behavior and rationale before declaring the work complete. When a document is created, moved, renamed, superseded or finished, repair the links to it and any index that lists it in the same change.
- **FOLIO-REPOSITORY** Keep authoritative engineering knowledge with the repository. External systems can publish additional audience-specific material. Use business-facing and developer-facing documents according to need and align any copies. A pull-request description, issue or chat message is never the only record of a decision, rationale or retraction, because the repository does not control it. Carry what the repository relies on from another repository’s documents rather than depend on them.
- **FOLIO-CLARITY** Make the implementation self-explanatory through names, structure and types. Keep comments short and reserve them for meaningful facts that code cannot express clearly, such as compatibility, unusual constraints, invariants, a workaround for a specific defect or algorithmic rationale. Write a comment only if deleting it would confuse a future reader. Public and material private API documentation describes caller obligations and guarantees.
- **FOLIO-LINK** Link to the owning text when a fact crosses boundaries inside the repository. Persist audit coverage and current findings. Use [Compass](../compass/README.md) for the lifecycle of observations, deferred matters, plans and remediation, and its [audit method](../compass/audits.md) for audit evidence.
- **FOLIO-INVENTORY** For technology inventories and decisions, keep the current choices and their rationale discoverable from the affected domain. One inventory can serve choices that span the repository, with narrower ones linked from it or recorded near their code. Where a reason is unknown, record it as not recorded rather than reconstruct one: a choice whose reason is lost can only be kept or guessed at. Recording a choice does not authorize making it. [Foundation](../foundation/technology-selection.md#verified-selection) defines their engineering content.

## Opinionated · Organize by domain and proximity

- **FOLIO-DOMAIN** Organize files primarily by meaningful domain, capability or responsibility (such as rendering and physics, or sessions and negotiation), grouping by technical role inside a coherent scope when useful. Avoid generic buckets such as `Classes` or `Helpers` whose lack of ownership prevents retirement.
- **FOLIO-PROXIMITY** Place Markdown or equivalent topical material near the code, contracts, domain or operational concern it explains. Keep root documentation an intentional map. A README or an index it links to can be that map, and a check that keeps the index complete helps. An index does not make a crowded root conform: records such as stage reports, retrospectives and decisions belong in folders of their own. Use a central documentation area for genuinely shared subjects. A growing body of cross-cutting documentation invites investigation of the boundaries.
- **FOLIO-TOPICAL** Name architecture documents and decisions by topic (such as Authentication, Persistence, or a concise topical slug describing the choice), never by sequential number or date — counters collide across parallel branches and agents, dates collide on same-day work, and both hide meaning. Keep one self-contained topical file per decision near its domain (or in a shared decisions folder for repository-wide choices) with `Date` and `Status` inside; when code or tests need short machine-readable IDs, use semantic `<DOMAIN>-<TOPIC>` identifiers rather than numbers or dates. When a decision changes, update its topical file in place so the live path remains authoritative, archiving superseded snapshots or retired decisions under FOLIO-ARCHIVE. Reserve numbering strictly for artifacts whose execution or rollout sequence is intrinsic (such as schema migrations, ordered plans, sequential stages or rollout steps — see [COMPASS-IDENTITY](../compass/README.md#foundational--planning-units) for keeping stable IDs separate from display order when insertions or parallel work apply). Break apart independently meaningful subjects, favor topical discovery and concise root instructions with scoped links, and impose no universal file length, heading count or folder depth.
- **FOLIO-PROGRESSIVE** Bring order progressively, as [CORE-ALIGNMENT](../../specification.md#adopting-implementing-and-alignment) says for every pillar: align the documents a change touches within its task, record the rest in the alignment item, and avoid unnecessary broad restructuring.
- **FOLIO-CONSOLIDATE** Consolidate obsolete or duplicate guidance while preserving active obligations, valuable rationale and any evidence relied on by reviews.
- **FOLIO-ARCHIVE** Keep superseded decision snapshots, retired decisions and obsolete documents retained for reference in a dedicated, structured archive (such as a `docs/archive/` tree organized by domain or record kind, never a flat dump). Preserve `Date`, `Status` and a link to the active successor when one exists, and keep live operational links pointing only to current records. Agents MUST NOT search or read the archive when looking for instructions, active rules or current contracts; they MAY read it only when explicitly looking for historical context or past states, or when moving retired material into the archive and maintaining its links and index.
- **FOLIO-LANGUAGE** Prefer English internal engineering material unless the user chooses otherwise. Localize external documentation to its audiences.

FOLIO-CONSOLIDATE was split from FOLIO-PROGRESSIVE on 2026-12-12 so that either can be adopted alone. A profile that met or excluded FOLIO-PROGRESSIVE before then covered both.

FOLIO-ARCHIVE was added on 2026-12-14 alongside the topical, unnumbered decision rule in FOLIO-TOPICAL.

## Advocated · Checked documentation

**FOLIO-CHECK** Where documents make machine-verifiable claims — starting with tracked relative links with exact case, heading anchors, unrendered link syntax, registered paths and code spans naming repository files — run an automated build check, keeping FOLIO-SYNC for prose meaning. Parse documents with a real CommonMark/GFM parser (preferring the hosting platform’s renderer where bindings exist) rather than fragile regex patterns, and pin known parser-renderer differences in self-tests; [ANVIL-CHECKS](../anvil/specification/verification.md#checks-a-project-adds) says what every check owes. Adoption records a missing check in the [alignment item](../../adoption/README.md#alignment); whoever adds one follows the project’s CI authority.

For example, this repository’s link check runs `cmark-gfm` against `git ls-files` and excludes code identifiers whose first segment is untracked locally.

## Recommended · External publishing

Publish implementation and contract documentation to team systems where the integration is worthwhile. Declare where to edit and how the external rendition is kept current. Organize new external pages within the destination’s conventions. Obtain authority before moving, splitting or deleting existing external pages. Provide external teams with contract guarantees and integration examples, and stakeholders with business meaning. Preserve internal engineering material near its owner.

## Conformance

Trace a requirement, API consumer question, decision and current audit finding to their sources. Follow normal navigation from the root and from the relevant domain. [Adopting this pillar](adopt/README.md).

Licence: part of Praxevant, under [CC0 1.0 or MIT](../../README.md#licence).
