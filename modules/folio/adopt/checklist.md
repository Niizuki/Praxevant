# Folio adoption steps

The [general checklist](general-checklist.md) sends you here once the files are installed. Copy these steps into the adoption record below it, and tick them the same way.

## Fill in

- [ ] Name the project’s domains and documentation folders in Documentation, along with where topical decision files live and the structured archive path (`<archive path, such as docs/archive/>`) in both the main file and Documentation. Where prose is a primary artifact, also name the authoritative text and the summaries, examples and guides that depend on it.

## Where disagreements usually arise

Look hardest at where documentation lives, the language it is written in and how it is kept current. Also compare how far tidying may widen a diff with any local rule that keeps diffs to their task, and who may add a check to the build with the authority the owner recorded.

## Check the project

- [ ] Check that the root README describes this project, not a template or a predecessor.
- [ ] Check that each major technology has a recorded reason for its choice, and record those that do not.
- [ ] Look for generic folders, such as `Common`, `Utils` or `Helpers`, and record what each holds.
- [ ] Count the documents at the root and record the kinds that belong in folders of their own, such as stage reports, retrospectives or decisions.
- [ ] Check existing decision records and archives: flag numbered or date-keyed ADRs, monolithic decision logs, or unstructured archive dumps; realign them to topical files updated in place or plan structural realignment, and verify the structured archive path is named in the main file so agents stay out of it during active searches.
- [ ] Check every relative link in tracked documents: that its target is tracked with exact case, that its heading anchor exists and that it renders as a link. Check paths written as code the same way, such as a file name in backticks, wherever they name the project’s own files. Record the broken ones. Propose a check that keeps links, anchors and code paths working, and record it as unmet until the owner approves it, as for any setup that changes CI. Where the check leaves anchors or code paths out, record that they are outside it.
