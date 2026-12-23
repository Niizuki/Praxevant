# Lost and buried rules, and contradictions, across the whole repository

**Date** 2026-12-23 · **Revision** `a0d91c0` with the new `FOLIO-SPLIT` · **Commissioned by** the owner, after one clause of a Folio rule turned out to be missing from the installed file · **Independence** six fresh readers without the history, each with its own part; the author verified and fixed their findings

**Question.** Which rules does the specification state that no installed file carries, which stand where the agent who needs them would not look, and where do two places give different answers?

**Method.** Three readers compared each pillar's specification with its installed files clause by clause, one read every installed file for contradictions, one compared the decisions, the changelog, the migration map and the feedback registers with today's rules, and one read everything else: front page, examples, samples, checklists, templates, trials and scripts. A script confirmed first that every rule ID marked `instruction` stands in an installed file. That check had passed all along, because an ID can stand beside text that leaves half its rule out.

## Lost: in the specification, in no installed file

| Rule | What was missing | Now in |
| --- | --- | --- |
| `INVARIANT-FEEDBACK` | A security problem in Praxevant is never posted as an issue | `rule-feedback.md` |
| `CONCORD-REVIEW-FIX` | A briefed reviewer changes nothing and reports; checking your own unfinished work, a stage's closing audit included, is no review, so you fix what you find | `closing-work.md`, `audits.md` |
| `CONCORD-OUTSIDE` | Stopping a process you did not start is an outside change | `decisions.md`, main file |
| `CONCORD-WHOLE`, `COMPASS-GATES`, `COMPASS-UNITS` | Phases as working slices through every layer; prerequisites stated as gates; an integration stage closes a chain | `planning.md` |
| `COMPASS-INDEX` | Where a question or an observation is recorded | `decisions.md` |
| `COMPASS-AUD-STRUCTURE`, `COMPASS-AUD-PROPOSE` (both without an ID until now) | Testing alternatives to the present structure; when to propose an audit | `audits.md` |
| `PRISM-OPERATIONS` | An operation that may have succeeded without confirming is shown as unknown, not failed | `ui.md` |
| `PRISM-NAVIGATION` (an unnamed paragraph of `PRISM-TRANSPORT` until now) | Routes, URLs and launch parameters are parsed once, in an adapter | `ui.md` |
| `PRISM-VARIANTS`, `PRISM-EXTENSIONS`, `PRISM-A11Y-CONTRACTS`, `PRISM-EXPLICIT-STATE` | Tokens inside the UI system; custom drawing; roles, text alternatives and announcements; a superseded result never replaces a newer one | `ui.md` |
| `ANVIL-UNRELIABLE-DEFECT`, `ANVIL-NO-SILENT-SKIP`, `ANVIL-CONFIRM-RECHALLENGE`, `ANVIL-CHECKS` | Tests pass alone and in any order; marking a test as expected to fail is a skip; report a planted mistake no test caught; keep a check's self-test | `testing.md`, `changing-tests.md`, `proving-tests.md` |
| `FOUNDATION-WARNINGS`, `FOUNDATION-PIPELINE`, `FOUNDATION-TRUST`, `FOUNDATION-CONFIG-TARGET`, `FOUNDATION-CONVENTIONAL`, `FOUNDATION-MIGRATE` | Warnings as errors for each new project or language; builds on change, not on a schedule; production refuses insecure settings and trusts no editable label; environments in files of their own; lightweight first; each migration once, in order | `reliable-code.md`, `choosing-technology.md`, `configuration.md`, `replacing-and-removing.md` |
| `KEYSTONE-TYPES`, `KEYSTONE-TYPED-DATA`, `KEYSTONE-CONFIG` | States that rule out invalid combinations; names in raw SQL from a fixed list, and never tested on production data; no invented default | `code-boundaries.md`, `files-and-queries.md` |
| `FOLIO-REPOSITORY`, `FOLIO-PROXIMITY`, `COMPASS-TRACKER-STATUS`, `CONCORD-STUCK` | An issue or a chat message is never the only record; reports and decisions in folders of their own; read the board’s real columns and leave closed child items closed; change something before the first retry | `documentation.md`, `tracker.md`, `decisions.md` |

## Buried: present, but where nobody would look

- The main file's task table never led to the files on replacing and removing, on packaging, on files and queries, or on issues and trackers. Their triggers are now in it.
- A test's own data stood in a row about workflows, and re-reading an instruction file that changed mid-session in the file on writing rules. Both moved to where the moment occurs.
- The rules not to write model names or adopting projects' names here stood in the trial guide and in a decision's history. They are in `AGENTS.md`, with the way to a release.

## Contradictions

| Between | Settled |
| --- | --- |
| *Reviews: change nothing* and *fix every broken promise before closing* | Your own unfinished work is fixed; in a review the owner asked for, the setting decides |
| The waiting list kept every workspace with an unmerged branch; the sweep removes a clean one and keeps its branch | The list now names a branch with unmerged work, or a workspace whose removal would lose uncommitted work |
| *Proactive deep rework* starts a rewrite; `decisions.md` asks first | The option is itself a standing delegation within its scope, as its own wording says |
| *Fix* every warning; record defects outside the task | Fix those your change causes or touches |
| Fresh review for every phase; only for work delivered on its own | The second |
| The first in-use review after three merges; or at the first checkpoint if sooner | The second |
| Eleven passages in six decision files, two migration-map scopes, the worked adoption example, the opt-out trial and the force-push checklist | Brought up to the rules in force |

## Defects found in tools and samples

- The update tool compared the wording of a setting's date marker, so a change of that wording would have reported every setting as changed. Fixed, with a self-test case that failed first.
- The ProjectEditor sample's dialogs did not move or contain focus, a late result could change another project, and raw markup passed to `AddContent` went unnoticed. Fixed in a change of their own, with tests that failed first and the focus checked in a browser.

## Second pass

Two more fresh readers checked the fixes on the same day, one the pillars and one everything else. They found no lost rule of real weight, and these, all fixed:

- Three of the fixes had made new contradictions: a security report could go out at the feedback level *none*; the audit file let a briefed reviewer fix what `closing-work.md` says they only report; and two sentences on a review the owner asked for overlapped.
- Three installed lines said more than their specification, which now says it too: the *Never* list, the standing delegation for deep rework, and raw SQL never run on production data.
- Work that opened no file: a permission or a standing wish the owner gives unasked, signs that an audit is due, a new project in the build, and issues in a project whose only tracker is GitHub.
- The migration map left out five changes a project has to act on.

What the search found led to [FOLIO-NAME](../decisions/topical-decisions-and-archive.md#named-so-it-is-not-buried-folio-name).

## Left as they are

Narrow clauses whose absence would rarely change what an agent does, such as field-level validation errors, metrics and log correlation, or what an older client shows for an unknown outcome: each line in an installed file costs every reader. The question whether the name Praxevant is legally clear, open in the [register](README.md#open-questions) and due before the first public release, is overdue; the owner decides when to settle it.

## Limits

The situations were reasoned from the text, not observed in agents at work. No check can tell whether an installed line carries every clause of its rule; a reading like this one has to. Repeat it before 1.0, or after a pillar's specification grows.
