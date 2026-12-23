# Topical decisions and structured archive

**Date** 2026-12-14, large documents 2026-12-23 · **Status** Accepted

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

## Named so it is not buried (`FOLIO-NAME`)

The owner ruled on 2026-12-23 that what should be more visible gets a name, in every project and not only for rules. The [search for lost rules](../audits/lost-rules-2026-12-23.md) prompted it: obligations without an ID could vanish unnoticed.

- **One name, one thing.** Most of the lost clauses stood under an ID that was present, so naming alone would not have saved them. One obligation to a name makes the existing coverage check notice.
- **In the main file,** because the moment to name something can come in any task.
- **Sparingly.** The rule gives signs for when to name and says to leave the rest. Naming everything would hide what matters again and lengthen every file.
- **No mass renaming.** Existing rules that hold several obligations are split when a change next touches them, because every split asks each adopting project to follow.

## Large documents split by subject (`FOLIO-SPLIT`)

The owner ruled on 2026-12-23 that large files are split into several in a structured way, with folders where they will be needed. Until then one clause of FOLIO-TOPICAL asked to break subjects apart, and the installed file did not carry it, so no project saw it. The splits that prompted it were of main instruction files, where Invariant already sets a limit. [FOLIO-SPLIT](../../modules/folio/README.md#opinionated--organize-by-domain-and-proximity) covers documents other than instruction files.

- **A sign, not a gate.** The size of about 20,000 characters prompts the look and fails nothing, in line with [the settled alternatives](README.md#settled-alternatives), where numeric thresholds prompt judgment and never act as gates. A length limit alone produces parts cut at an arbitrary place, which are harder to read than the whole.
- **A folder at the first split where more parts are likely,** because moving the files a second time breaks the links again.
- **Documents, not source code.** The owner said “large files”; the rule reads that as documents, which is what Folio governs. How code is divided follows its responsibilities, which [Keystone](../../modules/keystone/README.md) owns.
- **A small edit does not trigger a split.** It records the split in the alignment item, so that one added line never rebuilds a document.
- **Here:** `adoption/README.md` holds two subjects, adopting and updating, and is to be divided when a change next reworks it. The changelog, the identifier migration map and the audit registers are histories and stay whole. `specification.md`, Concord's README and `modules/invariant/feedback.md` are slightly over the size and each is one contract, read whole when its subject comes up; they stay.
