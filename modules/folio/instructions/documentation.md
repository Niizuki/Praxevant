# Documentation

Secondary · Folio. Open this when writing, moving or retiring a document, including a record, register or readme a change updates, or deciding where a file goes.

| When you | Do this |
| --- | --- |
| change behavior or a contract | Update the affected documents before you call it done. [FOLIO-SYNC] |
| create, move, rename, supersede or finish a document | In the same change, repair the links to it and the index that lists it. [FOLIO-SYNC] |
| change the scope or force of a claim | Update the texts that depend on it, such as summaries, examples and guides. Say whether each statement is a requirement, a recommendation, an assumption or a finding. [FOLIO-SYNC] |
| define or change a contract or API | Document its guarantees, errors and use, with an example. [FOLIO-RECORD] |
| write a document that grows large, or add to or rework one that is | Past about 20,000 characters, or sooner where most readers must load a long text to reach a short part, check whether it holds subjects that can stand alone. If it does and your task writes or reworks much of it, split it as *Split a large document by subject* below says. For a smaller edit, leave it whole and add the split to the alignment item. [FOLIO-SPLIT] |
| make a lasting decision | Write down the reason where the next reader will look, never only in a pull request, an issue or a chat message. [FOLIO-RECORD, FOLIO-REPOSITORY] |
| change or retire a decision or document | Update the topical file in place. Move a snapshot or retired document kept for history into `<archive path, such as docs/archive/>`, in a folder for its domain or record kind, never a flat dump, with `Date`, `Status` and a link to the active record. Keep live links pointing at current files. [FOLIO-TOPICAL, FOLIO-ARCHIVE] |
| choose or replace a technology | Record the choice and its reason where readers of the affected code will find them. A choice that spans the repository can sit in one central inventory. If the reason is unknown, write “not recorded” rather than guess. Recording a choice does not authorize making it. [FOLIO-INVENTORY] |
| write a claim a machine could check, such as a link, a path, a heading or an ID a record cites | Make sure a check fails the build when it goes false. A link check walks links with a CommonMark or GFM parser rather than matching patterns. If there is none, build one from Praxevant's `modules/folio/tools/check_links.py` where the project lets agents change CI, and otherwise propose it. Keep what no check covers current by hand. [FOLIO-CHECK] |
| need a fact written elsewhere in this repository | Link to it. [FOLIO-LINK] |
| rely on a document in another repository | Carry what you rely on here, with a link to the source. [FOLIO-REPOSITORY] |
| publish outside the repository, including a pull-request description | Keep the original here and say how the copy stays current. [FOLIO-REPOSITORY] |

## Where things go

- Group files by domain first. Within a domain, group by role where the split helps, such as layers whose dependency direction the build checks. Avoid buckets such as Helpers, which nobody owns. [FOLIO-DOMAIN]
- Put a document next to what it explains, and keep the root a short map. Reports, retrospectives and decisions go in folders of their own. [FOLIO-PROXIMITY]
- Name documents and decisions by topic, never by sequential number or date, which collide across branches and hide meaning. Keep one self-contained file per decision near its domain or in a shared decisions folder, with `Date` and `Status` inside. Where code cites short tokens, name a domain, then a topic (such as `AUTH-SESSION`). Number only intrinsic execution order, such as schema migrations or rollout steps, and there too give a plan or stage an ID of its own beside its number. [FOLIO-TOPICAL]
- Split a large document by subject, or by the work that needs each part: one file each, named for what it holds, never `part-2` and never at an even length. Leave a short map at the original path that says what each file holds and when to open it. Where more parts are likely, give them a folder of their own at once, next to the map. Move the text unchanged, and lose no rule, ID, reason or evidence. Keep whole what is read whole, such as a procedure, contract or lookup table, and records kept as history. Where the split would hide your own change from review, make it a change of its own. The main file and the task files are split only as `reference/writing-instructions.md` says. [FOLIO-SPLIT]
- Reorganize only the documents your task touches, and put the rest in the alignment item. [FOLIO-PROGRESSIVE]
- When you merge stale or repeated guidance, lose nothing that still applies: obligations, reasons and evidence a review relied on. [FOLIO-CONSOLIDATE]
- Write internal material in English unless the owner chose another language, and documents for users in the languages they read. [FOLIO-LANGUAGE]

**Before you finish,** start at the root and check that you can find what you changed and why. If you cannot, neither can the next reader: link it from the document that owns its area.
