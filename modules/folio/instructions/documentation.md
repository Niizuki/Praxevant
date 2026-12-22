# Documentation

Secondary · Folio. Open this when writing, moving or retiring a document, including a record, register or readme a change updates, or deciding where a file goes.

| When you | Do this |
| --- | --- |
| change behavior or a contract | Update the affected documents before you call it done. [FOLIO-SYNC] |
| create, move, rename, supersede or finish a document | In the same change, repair the links to it and the index that lists it. [FOLIO-SYNC] |
| change the scope or force of a claim | Update the texts that depend on it, such as summaries, examples and guides. Say plainly whether each statement is a requirement, a recommendation, an assumption or a finding. [FOLIO-SYNC] |
| define or change a contract or API | Document its guarantees, errors and use, with an example. [FOLIO-RECORD] |
| make a lasting decision | Write down the reason where the next reader will look. [FOLIO-RECORD] |
| change or retire a decision or document | Update the topical decision file in place so the live path stays current. Move any prior snapshot or retired document kept for historical reference into `<archive path, such as docs/archive/>` under its domain or record-type folder, preserving `Date`, `Status` and a link to the active record, and keep live links pointing at current files. [FOLIO-TOPICAL, FOLIO-ARCHIVE] |
| choose or replace a technology | Record the choice and its reason where readers of the affected code will find them. A choice that spans the repository can sit in one central inventory. If the reason is unknown, write “not recorded” rather than guess: a lost reason can only be kept or guessed at. Recording a choice does not authorize making it. [FOLIO-INVENTORY] |
| write a claim a machine could check, such as a link, a path, a heading or an ID a record cites | Make sure a check fails the build when it goes false. A link check parses each document with a CommonMark or GFM parser and walks its links, rather than matching patterns. If none does, build one, starting from Praxevant's `modules/folio/tools/check_links.py`, when the project lets agents change CI, and otherwise propose it. Keep what no check covers current by hand. [FOLIO-CHECK] |
| need a fact written elsewhere in this repository | Link to it. [FOLIO-LINK] |
| rely on a document in another repository | Carry what you rely on here, with a link to the source. [FOLIO-REPOSITORY] |
| publish outside the repository, including a pull-request description | Keep the original here and say how the copy stays current. A pull-request description is never the only record of a decision or its reason. [FOLIO-REPOSITORY] |

## Where things go

- Group files by domain first. Within a domain, group by role where the split helps, such as layers whose dependency direction the build checks. Avoid buckets such as Helpers: nobody owns them, so nothing in them is ever retired. [FOLIO-DOMAIN]
- Put a document next to what it explains, and keep the root a short map. A crowded root hides the few documents a newcomer needs. [FOLIO-PROXIMITY]
- Name documents and decisions by topic, never by sequential number or date (counters and same-day dates collide across branches and hide meaning). Keep one self-contained topical file per decision near its domain or in a shared decisions folder with `Date` and `Status` inside; use semantic IDs that name a domain, then a topic (such as `AUTH-SESSION`), where code cites short tokens. Reserve numbering strictly for intrinsic execution order such as schema migrations, ordered plans, sequential stages or rollout steps (keeping stable IDs separate from display order when insertions or parallel work apply). [FOLIO-TOPICAL]
- Reorganize documents as *Align what you touch* in the main file says: those your task touches, and the rest in the alignment item. [FOLIO-PROGRESSIVE]
- When you merge stale or repeated guidance, lose nothing that still applies: obligations, reasons and evidence a review relied on. [FOLIO-CONSOLIDATE]
- Keep `<archive path, such as docs/archive/>` structured by domain or record kind, never a flat dump. Do not search or read it when looking for active instructions, rules or contracts; read it only for explicit historical context or past states, or while moving retired material into the archive. [FOLIO-ARCHIVE]
- Write internal material in English unless the owner chose another language, and documents for users in the languages they read. [FOLIO-LANGUAGE]

**Before you finish,** start at the root and check that you can find what you changed and why. If you cannot, neither can the next reader: link it from the document that owns its area.
