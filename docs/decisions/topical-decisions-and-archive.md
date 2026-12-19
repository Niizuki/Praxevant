# Topical decisions and structured archive

**Date** 2026-12-14 · **Status** Accepted

## Topical, non-numbered, non-date-keyed decisions (`FOLIO-TOPICAL`)

Sequential decision numbers (e.g. `ADR-042`, `D-YYYY-MM-DD-NNN`) and date-based identifiers create artificial merge collisions across parallel branches and agents, collide whenever multiple decisions land on the same day, and hide meaning behind opaque tokens. [FOLIO-TOPICAL](../../modules/folio/README.md#opinionated--organize-by-domain-and-proximity) now forbids numbered and date-keyed architecture or decision records:

- Each lasting decision uses a **topical file name/slug** placed next to the domain it governs (or in a shared folder such as `docs/decisions/` for repository-wide governance choices), keeping `Date` and `Status` inside the document rather than in its identifier or filename. Parallel agents working on independent topics never collide, while two changes touching the same file signal a real design conflict.
- When code, tests, or specifications need short machine-readable identifiers, use semantic `<DOMAIN>-<TOPIC>` tokens rather than sequential counters or dates. Numbering stays reserved strictly for artifacts whose execution or rollout order is intrinsic, such as schema/data migrations, ordered plans, sequential stages or rollout steps (separating display order from stable IDs per [COMPASS-IDENTITY](../../modules/compass/README.md#foundational--planning-units) when insertions or parallel work apply).
- When an active decision evolves, **update its topical file in place** so the live link and file path remain authoritative rather than accumulating chained numbered addenda.

## Structured archive isolated from active searches (`FOLIO-ARCHIVE`)

When superseded snapshots, retired decisions, or obsolete records are retained for historical reference instead of deleted, keeping them beside live guides pollutes agent grep/read passes with stale rules. [FOLIO-ARCHIVE](../../modules/folio/README.md#opinionated--organize-by-domain-and-proximity) establishes a structured historical archive (such as `docs/archive/`, organized by domain or record kind rather than a flat dump) alongside a primary instruction guard in [`adoption/templates/project-instructions.md`](../../adoption/templates/project-instructions.md):

- Archived files preserve `Date`, `Status`, and a link to any active replacement while keeping operational links pointing only at current documents.
- Agents **must not** search or read the archive when looking for instructions, active rules, or current contracts; they read it only when explicitly checking historical context or past states, or when archiving retired material and repairing links.

Praxevant adopts both rules here by splitting its former monolithic repository decision log into topical decision files under [`docs/decisions/`](README.md) and archiving superseded point-in-time rulings under [`docs/archive/decisions/`](../archive/README.md).
