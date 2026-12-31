# Identifier migration map

On **2026-12-13**, Praxevant retired the formal-acronym prefixes (`PX-*`, `P1`–`P8`, `EXE-*`, `VER-*`, `EXC-*`, `CON-*`, `SE-*`, `TSUI-*`, `MEA-*`, `SDP-*`, `EKA-*`, `AEC-*`, `EI-*`, `SIA-*`) in favor of uniform brand prefixes (`CORE-*` for the umbrella and `<PILLAR>-*` for each pillar), and remixed daily execution/review/observation and agent-tool ownership cleanly between **Concord**, **Compass**, and **Keystone**. Use this table when updating an existing adoption record or status list.

The `Scope` column classifies each identifier:

- `instruction`: carried directly in installed task files (`modules/<pillar>/instructions/**`), the [project template](../adoption/templates/project-instructions.md), or [`adoption/owner-settings.md`](../adoption/owner-settings.md).
- `spec-only`: defined in a specification and carried in [adoption checklists](../adoption/README.md) or project collaboration records (`CONCORD-CONSULTATION-STYLE`) rather than installed task files.
- `retired`: withdrawn identifier replaced by a newer brand identifier.

## Normative deltas by instruction file

### 0.3.0

Many lines of the installed files are reworded without a change of meaning, so let [`update_installed.py`](../modules/invariant/tools/update_installed.py) carry them over. What changes, and what is left for you:

- **Main file, *Always*** [INVARIANT-LOADING, INVARIANT-RELOAD, new IDs for a paragraph that had none]: the opening paragraph is now two, and both belong to the [baseline](../specification.md#baseline-and-essential-questions). A project's own wording or hook for reloading after a compaction stays beside them.
- **New file at the *regular* feedback level,** [`reference/in-use-review.md`](../modules/invariant/instructions/reference/in-use-review.md) [INVARIANT-IN-USE, split from INVARIANT-FEEDBACK]: move the filled-in checkpoints, transcript folder, command and merge count of the *In-use evaluation* section of `rule-feedback.md` there, then remove that section. Its row in the main file and the in-use paragraph of the Praxevant section name the new file. Below the regular level, install neither the file nor the row.
- [`reference/delegating.md`](../modules/concord/instructions/reference/delegating.md) [CONCORD-DELEGATE]: the lines for every brief changed; copy them again into any brief template the project keeps. Check once whether the project's tool resumes a delegate that ended its turn.
- [`closing-work.md`](../modules/concord/instructions/closing-work.md) and [`audits.md`](../modules/compass/instructions/audits.md) [CONCORD-REVIEW-FIX]: a briefed reviewer may correct wording. Retire a recorded deviation or open question that only asked for this. One that lets such a reviewer fix more stays.
- [`version-control.md`](../modules/concord/instructions/version-control.md) [CONCORD-CHANGES, CONCORD-MERGE, CONCORD-SWEEP]: the rows on a merged branch and on sweeping are now sections, *After a merge* and *Sweeping*; carry the filled-in branch check over. New: using a branch name again, and running the full check once reviews are settled.
- [`planning.md`](../modules/compass/instructions/planning.md) and [`documentation.md`](../modules/folio/instructions/documentation.md) [COMPASS-IDENTITY, FOLIO-TOPICAL]: new stages get an ID named for what they are. Rename nothing that exists.
- [`reference/checking-claims.md`](../modules/anvil/instructions/reference/checking-claims.md) and [`reference/proving-tests.md`](../modules/anvil/instructions/reference/proving-tests.md) [ANVIL-EVIDENCE-CONTENT, ANVIL-CONFIRM-RECHALLENGE]: claimed ranges and control runs.
- **Owner settings:** no option and no compiled line changes.
- **Copied script:** replace a copy of [`list_instruction_reads.py`](../modules/invariant/tools/list_instruction_reads.py).

### 0.2.7

Most installed files gain a line or two that their specification already had, so let [`update_installed.py`](../modules/invariant/tools/update_installed.py) from this release carry them over. What changes, and what is left for you to fill in or decide:

- **Main file, lists under `## Owner`** [CONCORD-BOUNDS]: *Tests & reviews* names marking a test as expected to fail; *Git & public* waits for a branch with unmerged work or a workspace whose removal would lose uncommitted work, not for a clean workspace; the *Never* line on secrets also names issues and pull requests.
- **Main file, new line** [FOLIO-NAME, new]: *Name what must not get buried*, below *Comment only what code cannot say*. Rename nothing for it; name things as work touches them.
- [`reference/contracts.md`](../modules/keystone/instructions/reference/contracts.md) [KEYSTONE-CONTRACT, new]: a new file, with a row in the main file and a pointer in `code-boundaries.md`, whose row on engines now leaves the content of a contract to it. Fill in how the project names and versions contracts today; introduce no scheme for it. A light adoption of Keystone installs it too. Existing contracts are read against it when work touches them.
- **Main file, reading line and task table:** re-read an instruction file that changes while you work; the rows for `audits.md`, `code-boundaries.md`, `reliable-code.md` and `decisions.md` name more work; a new row names `reference/tracker.md`. A project that keeps issues, such as on GitHub, but left that file out installs it now; one without issues or a tracker leaves the row out.
- [`decisions.md`](../modules/concord/instructions/decisions.md): fill in where questions and observations are recorded, and the path of the collaboration record; a project without one leaves that sentence out. Move any standing authority, exclusion or temporary mandate that record still holds to the main file’s owner section, with its date and scope. Where the owner chose *Proactive deep rework*, that choice is a standing delegation within its scope.
- [`closing-work.md`](../modules/concord/instructions/closing-work.md) [CONCORD-REVIEW]: a fresh reviewer is for work delivered on its own, a substantial change or a stage; you review a phase inside it yourself.
- [`closing-work.md`](../modules/concord/instructions/closing-work.md) and [`audits.md`](../modules/compass/instructions/audits.md) [CONCORD-REVIEW-FIX]: you fix your own unfinished work; a reviewer you brief only reports. A project whose owner lets briefed reviewers fix keeps that as a recorded deviation.
- [`documentation.md`](../modules/folio/instructions/documentation.md) [FOLIO-SPLIT, new]: one row and one bullet. List the live documents past about 20,000 characters that hold separable subjects in the alignment item.
- [`reference/writing-instructions.md`](../modules/invariant/instructions/reference/writing-instructions.md) [INVARIANT-IDENTITY, new ID, split from INVARIANT-CLASSIFY; INVARIANT-INS-TRACE]: each rule has a name of its own, and a copy is compared clause by clause.
- [`ui.md`](../modules/prism/instructions/ui.md) [PRISM-NAVIGATION, new ID, split from PRISM-TRANSPORT]: rows for navigation, unconfirmed operations and custom drawing.
- [`audits.md`](../modules/compass/instructions/audits.md) [COMPASS-AUD-STRUCTURE, COMPASS-AUD-PROPOSE, new IDs for sections that had none].
- [`rule-feedback.md`](../modules/invariant/instructions/reference/rule-feedback.md): a security problem in Praxevant goes to the owner or through private reporting, and the first in-use review is due after three merges or at the first checkpoint, whichever is sooner.
- **Moved clause:** running builds on change, not on a schedule, moved from `FOUNDATION-WARNINGS` to `FOUNDATION-PIPELINE`. A project that excluded either checks the other.
- [`reference/delegating.md`](../modules/concord/instructions/reference/delegating.md): copy the lines for a brief from the file each time.
- **Owner settings:** no option and no compiled line changes; only the placeholder of a default's marker does. Leave installed lines as they are.
- **A project that forbids every force push** also changes the *Git & public* line of the main file’s waiting list to `force-pushing any branch`, and lists the changed line under `--deviations`.
- **Tool:** a project updated to 0.2.5 or 0.2.6 with the tool checks that its own list items in the main file still stand in their lists.

### 0.2.6

- No rule, installed file or owner setting changes. A project at 0.2.5 needs only its recorded revision moved.
- **Tool:** run updates with [`update_installed.py`](../modules/invariant/tools/update_installed.py) from this release or later, and replace a copy the project keeps. It refuses a manifest whose paths lead outside the project; where yours does so on purpose, move that file into the project or update it by hand.

### 0.2.5

- **Main file, the three zones** ([CONCORD-BOUNDS](../modules/concord/README.md#scope-boundaries-and-tool-permissions)): the reserved list under `## Owner` now stands between *On your own* and *Never*. Add both, and the *Rules* line in the reserved list. Its *Git & public* line no longer covers shared branches, which are in *Never*. Where a rule or grant of the owner's conflicts with a *never* line, it stays in force until they decide: write beside that line *open: the owner’s rule of `<date>` stands until they decide*, and put the question to them with a recommendation (`CORE-AUTHORITY`). List the three zones in plain words in the update's report.
- **Main file, other lines:** *Stay within the task* points to the *Never* list for a rule stated later; *Report truthfully* keeps what was seen apart from what is inferred or recalled; the reading line re-opens files after a compaction for the work that remains; the `decisions.md` row names changing a rule and making an exception to one.
- **Exceptions** (`CONCORD-EXCEPTION`, new; two new rows in [`decisions.md`](../modules/concord/instructions/decisions.md)): move exceptions in force beyond one task to the status file with a reason, date, who decided and an end. An older one with no end stays in force, marked *no end recorded*, and is listed once for the owner. Rules with the status *excluded* stay as they are.
- [`version-control.md`](../modules/concord/instructions/version-control.md) and [`audits.md`](../modules/compass/instructions/audits.md) [CONCORD-SWEEP, COMPASS-AUDIT]: an audit lists stale workspaces and removes them only where fixes are allowed; the window is 7 days, and one a paused session uses stays.
- [`testing.md`](../modules/anvil/instructions/testing.md), step 2 [ANVIL-RED-NOT-STUB], and [`documentation.md`](../modules/folio/instructions/documentation.md) [FOLIO-LANGUAGE]: a stub's failure is explained, and the owner's choice of another language, which the installed wording had lost, is back. Where the owner chose another language, drop a deviation that only recorded it.
- [`reference/delegating.md`](../modules/concord/instructions/reference/delegating.md) [CONCORD-DELEGATE]: the lines for every brief changed; copy them again into any brief template the project keeps.
- [`reference/writing-instructions.md`](../modules/invariant/instructions/reference/writing-instructions.md) [INVARIANT-INS-AUDIENCE]: fill in the main file's length limit, `<20,000>` characters by default, and compare the main file with it.
- [`testing.md`](../modules/anvil/instructions/testing.md) and [`reference/changing-tests.md`](../modules/anvil/instructions/reference/changing-tests.md) [ANVIL-UNRELIABLE-DEFECT, ANVIL-NO-SILENT-SKIP]: a skip the owner approved that outlasts its task is recorded in the status file as an exception, with its end.
- **Merging setting:** the default is now named *Leave for owner while present*; its compiled line is unchanged.
- **Copied script:** replace a copy of [`list_instruction_reads.py`](../modules/invariant/tools/list_instruction_reads.py), which now says which reads it left out.

### 0.2.4

- **Main file:** *Stay within the task* says that until the owner answers a conflict, a rule they stated stands. Look for a rule of the owner's that an earlier adoption put on hold for a Praxevant rule: put it back in force, with the open question beside it, and tell the owner.
- [`reference/delegating.md`](../modules/concord/instructions/reference/delegating.md): the lines for every brief ask for each rule file in a call of its own and for the last heading seen of each in the report; a reviewer who runs tests is also given `testing.md`.
- **Copied script:** replace a copy of [`list_instruction_reads.py`](../modules/invariant/tools/list_instruction_reads.py), which listed a file as read whole although the harness had cut its output short.

### 0.2.3

No installed file changes. Move the recorded revision to 0.2.3. An owner who allowed feedback was told that it is anonymous; it leaves out the project, but GitHub shows the account that posts it ([CORE-FEEDBACK](../modules/invariant/feedback.md#asking-the-owner)). Tell them in the update's report, and change the level if they ask.

### 0.2.2

- **Manifest** `docs/adoption/praxevant.json` (optional): written once by `update_installed.py init`, as the [update procedure](../adoption/README.md#updating-an-existing-adoption) says. Check that its pillars and revisions match the adoption record.
- **Reviews** ([CONCORD-REVIEW-FIX](../modules/concord/README.md#owner-settings)): the main file's owner section gains `Reviews: <compiled line>`, default *report only*, after *Issues and tasks*. A project rule that review findings are fixed when found grants more than *Fix small findings*: keep it on this line in the owner's words, such as `Reviews: fix review findings when found (chosen <date>). [CONCORD-REVIEW-FIX]`. The waiting list says “letting a review change more than the *Reviews* setting allows”.
- **Checks** (`ANVIL-CHECKS`): a new row in the special cases of [`testing.md`](../modules/anvil/instructions/testing.md), and “an automated check” in its row of the main file's task table; its paragraph on what a review may change points to the *Reviews* setting. Existing checks that pass when they read nothing go into the alignment item.
- **Folio's tidying line** in [`documentation.md`](../modules/folio/instructions/documentation.md) [FOLIO-PROGRESSIVE] follows *Align what you touch*. A local rule that keeps each diff to its task is stricter and stays, as a recorded deviation.
- **Anvil add-ons:** a project that installed an add-on for authority boundaries, static gates or bounded review removes it, because FOUNDATION-REFUSE, FOUNDATION-WARNINGS, KEYSTONE-PUBLIC-CONTRACT and CONCORD-ROUNDS cover it; a different review limit goes into the line for CONCORD-ROUNDS. The others take their `ANVIL-ADDON-*` ID.
- **Markers and queued confirmations:** drop “awaiting owner confirmation” from a setting line's *inferred* marker, keeping its date, and remove the questions in the status file that only ask the owner to confirm a default. The defaults stand until the owner changes them.
- [`audits.md`](../modules/compass/instructions/audits.md) [COMPASS-AUD-FINDINGS]: an audit fixes defects only as the *Reviews* setting allows, and names a material defect left unfixed.
- **Waiting list:** its *External* line exempts what *Delivery*, *Merging* and *Issues and tasks* allow in the project's own repository and tracker, and feedback to Praxevant at the level the owner chose; the outside-change row of [`decisions.md`](../modules/concord/instructions/decisions.md) refers to it.
- **Light adoptions** record the files and rules they left out as *excluded*, “light adoption, until a full adoption is asked for”, where the record says *waiting*.
- **Copied script:** replace a copy of [`list_instruction_reads.py`](../modules/invariant/tools/list_instruction_reads.py), which now also reads Codex CLI transcripts and tells the harness itself; a command that names `--harness claude-code` still works.
- Eighth feedback round, wording to carry over: the *finish* row of [`ui.md`](../modules/prism/instructions/ui.md) [PRISM-ENFORCEMENT], step 2 of [`closing-work.md`](../modules/concord/instructions/closing-work.md) [CONCORD-REVIEW], step 3 of [`reference/proving-tests.md`](../modules/anvil/instructions/reference/proving-tests.md) [ANVIL-CONFIRM-RECHALLENGE], the unknown-or-invalid row of [`reliable-code.md`](../modules/foundation/instructions/reliable-code.md) [FOUNDATION-REFUSE], and, in [`reference/rule-feedback.md`](../modules/invariant/instructions/reference/rule-feedback.md) [INVARIANT-FEEDBACK], the first review after three merges and an owner's ruling to always see drafts first.
- **Main file:** a new primary rule, *Align what you touch* [CORE-ALIGNMENT], after *Write for the owner in plain words*, kept in every adoption. The status file gains the alignment item ([alignment](../adoption/README.md#alignment)): add it, as *evaluate for alignment* or as the alignment task from the pillars' check findings.
- [`ui.md`](../modules/prism/instructions/ui.md): screens are built from the project's frontend library, and a project without a user interface has development frontends over its command-line and service entry points ([PRISM-DEV-UI](../modules/prism/specification/conformance.md)); record the library and frontends in the alignment item where they are missing. Its message-text row records a missing typed reason in the alignment item.
- **Baseline** ([CORE-BASELINE](../specification.md#baseline-and-essential-questions)): any project that does not have it, such as one that adopted without Concord, took a light adoption or recorded it as waiting, installs [`reference/delegating.md`](../modules/concord/instructions/reference/delegating.md) and its *Handing work to another agent* row in the main file's task table.
- **Main file:** a new primary rule, *Write for the owner in plain words* [CONCORD-INVOLVEMENT], after *Stay within the task*; it is kept in every adoption, as *Stay within the task* is.
- [`testing.md`](../modules/anvil/instructions/testing.md) and [`ui.md`](../modules/prism/instructions/ui.md): the opening lines carry no version any more, because the Praxevant revision in the main file names the text. In adoption records, drop separate Anvil and Prism versions; `ANVIL-CLASSIFY` uses the general [statuses](../adoption/templates/adoption-record.md#statuses).
- **Issues and tasks** ([COMPASS-TRACKER-ACCESS](../modules/compass/README.md#external-trackers)): the main file's owner section gains `Issues and tasks: <compiled line>`, default *Update what they finish* (comment on items the work touches and close those it resolves), including in projects without Compass; [`reference/tracker.md`](../modules/compass/instructions/reference/tracker.md) reads it instead of keeping its own grant. Carry over what the owner decided before, in their words and with its date: a grant to create or close items is *Manage the list* or a narrower line of their own, and an owner who keeps the list alone has *Look only*. Where the owner never answered, the default used to be to change nothing and now lets agents comment and close, so name it in the update's report.
- **Owner settings are installed in every adoption** ([CORE-SETTINGS](../specification.md#owner-settings)): the main file's owner section gains `Planning expansions: <compiled line>` [CORE-EXPANSIONS], and a project that adopted only some pillars installs every setting in [owner settings](../adoption/owner-settings.md), each at its default marked *inferred* unless the owner chose. [`planning.md`](../modules/compass/instructions/planning.md) loses its `Planning expansions` line, and its row reads the rung from the owner section: move a chosen rung there with its date.
- **Main file:** the reading line says to read each file, or the section a brief names, to its end, in parts each starting where the last ended; the `documentation.md` row names a record, register or readme a change updates; the `reference/checking-claims.md` row also covers writing in any document what a check or test covers (#303, #307, #325, #329).
- [`reference/delegating.md`](../modules/concord/instructions/reference/delegating.md): a fixed block every brief and resume message carries (check the task table, read to the end, re-read task files after compaction); a brief may name sections of a long file and says what to do with a defect outside the piece; the target's `AGENTS.md` is read from disk unless the coordinator knows it is identical to the copy its session loaded; a cost bullet (`CONCORD-DELEGATE`, #316, #319, #321, #324, #333).
- [`closing-work.md`](../modules/concord/instructions/closing-work.md): step 5's round limit may be set by the owner for an area, and the record names it (`CONCORD-ROUNDS`, #320).
- [`decisions.md`](../modules/concord/instructions/decisions.md): an owner's answer is recorded in the repository in the session, in a change of its own where open branches own its file (`CONCORD-BOUNDS`, #316).
- [`reference/rule-feedback.md`](../modules/invariant/instructions/reference/rule-feedback.md): step 4 names a transcript kept in another environment, and runs an invented task in the harness the work ran in (`INVARIANT-FEEDBACK`, #314).
- [`reference/writing-instructions.md`](../modules/invariant/instructions/reference/writing-instructions.md): the *add to the main file* row judges a split by what a typical task loads in all; the *claim they work* row names a harness refusal and interim evidence from a subagent given only the task and told to read every instruction file from disk (`INVARIANT-INS-AUDIENCE`, `INVARIANT-INS-VERIFY`, #322, #323).
- [`reference/changing-tests.md`](../modules/anvil/instructions/reference/changing-tests.md): the self-skip row names an operating-system feature and says such a test never ends as passed (`ANVIL-NO-SILENT-SKIP`, #307).
- [`reference/checking-claims.md`](../modules/anvil/instructions/reference/checking-claims.md): its opening line covers writing in any document what a check or test covers; Anvil's decision table installs it where readmes or records say so (#329).
- [`documentation.md`](../modules/folio/instructions/documentation.md): its opening line names a record, register or readme a change updates (#307).
- [`documentation.md`](../modules/folio/instructions/documentation.md): the `FOLIO-CHECK` row names Praxevant's `modules/folio/tools/check_links.py` as a starting point, and the topical-names line no longer writes an ID shape in angle brackets.
- [`version-control.md`](../modules/concord/instructions/version-control.md): the *have merged your own work* row says where to run `git branch -d` (`CONCORD-MERGE`).
- [`reference/rule-feedback.md`](../modules/invariant/instructions/reference/rule-feedback.md): the count of merges starts from the pull request the status line names, where it names one (`INVARIANT-FEEDBACK`).
- [`testing.md`](../modules/anvil/instructions/testing.md): a *Special cases* row for runs over about five minutes, which keep their full results in `<results folder>` and delete them once superseded or deprecated (`ANVIL-RESULTS-KEPT`, new); fill in the placeholder as [Anvil's checklist](../modules/anvil/adopt/checklist.md) says.

### 0.2.1

This list covers the 0.2.1 work after the 0.2.0+ revisions most adopters pinned. Updating from `0.2.0` itself (`b5dc30e`), also apply the changes the sections below and the [changelog](../CHANGELOG.md) record after 0.2.0, among them rework depth, planning expansions and `FOLIO-ARCHIVE`. In every case list the delta with `compare_installed.py --pin <old pin> --to v0.2.1`, and where the project keeps its own wording, which that comparison cannot match, read `git diff <old pin> v0.2.1 -- adoption modules` as well.

- **Main file:** a `Candor` line under `## Owner` (`CONCORD-CANDOR`, default *risks*; under autonomy pushback is recorded for the owner's return, the recommendation taken and work continued); the reading line asks for each file to be read to its end; the `reliable-code.md` row names command-line arguments, request parameters and files users write, and the `ui.md` row covers text or behavior added to an existing screen; the `Outside the project` line, recompiled from its [settings](../adoption/owner-settings.md) row with its marker kept, stops own processes by PID only, never by name or a tool’s stop-all command (#296, #297); a `Candor` *proactive* line takes the corrected compiled line (#294).
- [`closing-work.md`](../modules/concord/instructions/closing-work.md): reviewer briefs name the reviewer's task files and hand over the artifact and its contract (`CONCORD-REVIEW`); the ready steps check whether an in-use review is due.
- [`decisions.md`](../modules/concord/instructions/decisions.md): a row for a repeated departure from a setting (`CONCORD-BOUNDS`); a fixed out-of-task defect goes in the change that found it where it belongs there (`CONCORD-OBSERVATION`, #287); the *stop a server or process you started* row also rules out a tool’s command that stops every instance, such as `dotnet build-server shutdown` (`CONCORD-OUTSIDE`, #296).
- **Main file, Defects outside the task:** the fix rungs' compiled lines say the same (#287).
- [`version-control.md`](../modules/concord/instructions/version-control.md): a row for every commit or push, checking what is staged (`CONCORD-CHANGES`); the *have merged your own work* row deletes a branch the host leaves only once checked with `<command, such as python check_leftover_branch.py BRANCH>`, and deletes as its output says: a plain push, never forced, or `git branch -d` for a branch only in the clone (`CONCORD-MERGE`, #295).
- [`reference/delegating.md`](../modules/concord/instructions/reference/delegating.md): every delegate reads `AGENTS.md` and its task files from disk (`CONCORD-DELEGATE`).
- [`reference/tracker.md`](../modules/compass/instructions/reference/tracker.md): the owner's grant may allow creating or closing items.
- [`reference/rule-feedback.md`](../modules/invariant/instructions/reference/rule-feedback.md): a due review may run as its own documentation pull request; merges counted by merge time, after the pull request that added the last review's status line; issues go to a recorded repository, `Niizuki/Praxevant` unless the owner named another, and step 1 searches that repository's issues; issues are anonymous, so the naming answer is gone and step 3 leaves out the project's name, its code and any path, link or identifier that contains the name.
- [`testing.md`](../modules/anvil/instructions/testing.md): step 4 names checks of what already holds; two new evidence traps.

Behavioral and structural changes from `0.1.0` to `0.2.0` (`b5dc30e`) and `0.2.1` (see [the changelog](../CHANGELOG.md) for exact commits) by target instruction file so updating adopters can inspect what changed without diffing every paragraph manually:

### Main file and owner settings

- [`adoption/templates/project-instructions.md`](../adoption/templates/project-instructions.md): Places primary rules and task tables near the top ahead of project sections; shrinks `Needed less often` from `15` rows to `7` via `2-hop` same-pillar routing (`audits.md` promoted to the main table; `closing-work.md` moved to Concord; `reference/agent-tools.md` moved to Keystone); compiles all standing settings into verbatim single lines under `## Owner` (`CORE-SETTINGS`: `CONCORD-ABSENCE`, `CONCORD-FANOUT`, `CONCORD-DELIVER`, `CONCORD-MERGE` with default branch deletion, `CONCORD-OUTSIDE`, `CONCORD-OBSERVATION` added in `0.2.0`, and `CONCORD-STEWARD` added in `0.2.1` `#246`); groups `Waits for the owner` (`CONCORD-BOUNDS`); scopes `## Always` primary bullets by selected pillars (`CONCORD-WHOLE`, `CONCORD-CHECKLIST`, `CONCORD-OBSERVATION`, `CONCORD-STUCK`, `FOLIO-CLARITY`, `0.2.1` `FOLIO-ARCHIVE` excluding `<archive path, such as docs/archive/>` from active instruction searches, `FOUNDATION-PRESERVE` naming migrations, `FOUNDATION-TRUST` / `FOUNDATION-ROBUST` secrets protection, whole-file and post-compaction re-read reminder, `Setup` line, and `CORE-FEEDBACK` at-checkpoint sampling).
- [`adoption/owner-settings.md`](../adoption/owner-settings.md): Holds full option tables for all six standing settings (`0.2.0`, including the 3-rung `CONCORD-OBSERVATION` option `#238`) plus the seventh setting `CONCORD-STEWARD` (*Rework depth*, `0.2.1` `#246`) and adoption-set scope matrix.

### Agent OS Kernel

- [`modules/concord/instructions/closing-work.md`](../modules/concord/instructions/closing-work.md) *(remixed from Compass `0.2.0`)*: Absorbed daily task, phase, and prose closure (`CONCORD-WHOLE`, `CONCORD-CLOSURE`, `CONCORD-READY`, `CONCORD-JOIN`, `CONCORD-REVIEW` across rounds, and `CONCORD-ROUNDS` excluding out-of-task defects and wording notes); early reading allowed; prose closures record assumptions and evidence types.
- [`modules/concord/instructions/decisions.md`](../modules/concord/instructions/decisions.md): Added `CONCORD-OUTSIDE` (ask before installs/global settings/edits outside the repo unless granted, and PID-only process termination `#240`), `CONCORD-BOUNDS` (grants never override harness tool permissions or cover secrets/paid/irreversible actions), `CONCORD-OBSERVATION` routing for out-of-task defects, and (`0.2.1` `#246`) the `CONCORD-STEWARD` rework-depth trigger.
- [`modules/concord/instructions/version-control.md`](../modules/concord/instructions/version-control.md): Added `CONCORD-MERGE` (merge-when-ready default under autonomy, merged branch deletion default `#227`, and host auto-deletion cleanup `#210`), opening pull requests under `CONCORD-DELIVER` (`#228`), `CONCORD-CHANGES` staging-only reset (`git reset --soft`), and branch-protection checks.
- [`modules/concord/instructions/reference/delegating.md`](../modules/concord/instructions/reference/delegating.md): Counts subagents across the whole task (`CONCORD-FANOUT`), instructs delegates to read target-checkout `AGENTS.md` from disk (`#235`) and self-check task rows as work expands, sizes phases for one run, commits finished work, and limits delegate feedback entries to friction triggers (`#239`).
- [`modules/concord/instructions/reference/working-unattended.md`](../modules/concord/instructions/reference/working-unattended.md): Migrated to `CONCORD-*` IDs (`CONCORD-ABSENCE`) and aligned with process-ID and outside-change limits.
- [`modules/compass/instructions/planning.md`](../modules/compass/instructions/planning.md): Focused on multi-unit scale plans (`COMPASS-UNITS`), prerequisite gates, phase sizing (`#229`), `COMPASS-STAGE-CLOSURE` (stages/campaigns, renaming *Epic* to *Campaign*), deferred-matter routing, cross-links to promoted `audits.md`, and (`0.2.1`) the 3-rung `Planning expansions` line + `COMPASS-EXPANSIONS` rule (*strict* default, *natural*, or *exploratory* quarantined under *Proposed expansions (uncommissioned)*).
- [`modules/compass/instructions/audits.md`](../modules/compass/instructions/audits.md) *(promoted from `reference/audits.md` `0.2.0`)*: Carries architectural and stage audits, unreliable-check hunting (`COMPASS-AUD-CONSTRUCTIVE`), freshness triggers (`COMPASS-AUD-FINDINGS`), stale worktree/branch sweeps (`CONCORD-SWEEP` 24-hour/own-finished-worktree criteria `#243`), falsification briefs (`#189`), and compiler-proof acceptance; daily task review steps moved to Concord.
- [`modules/compass/instructions/reference/tracker.md`](../modules/compass/instructions/reference/tracker.md): Added `COMPASS-TRACKER-STATUS` and `COMPASS-TRACKER-HANDOFF`.
- [`modules/invariant/instructions/reference/writing-instructions.md`](../modules/invariant/instructions/reference/writing-instructions.md): Added `INVARIANT-INS-AUDIENCE` (one-time setup kept out, main file near template rank), `INVARIANT-INS-PLACE` (`2-hop` routing, mid-task triggers in the main file, clause-by-clause local overrides recorded as deviations), and `INVARIANT-INS-VERIFY` (fresh clean-session test rule vs subagents `#170`).
- [`modules/invariant/instructions/reference/rule-feedback.md`](../modules/invariant/instructions/reference/rule-feedback.md): Replaced per-task logging with checkpoint transcript sampling (`list_instruction_reads.py`), union-merge feedback logs, owner standing feedback overrides, and (`#237`) no empty reviews or counter resets when only the reviewing session ran.

### Engineering Pillars

- [`modules/anvil/instructions/testing.md`](../modules/anvil/instructions/testing.md): Updated to `0.1.5-draft` (`software-engineering` profile), added `2-hop` pointers to `reference/` files, explicit final-run scope, and evidence traps.
- [`modules/anvil/instructions/reference/proving-tests.md`](../modules/anvil/instructions/reference/proving-tests.md): Added verification that a test mutation actually applies and builds before trusting a mutant result (`#220`–`#230`).
- [`modules/anvil/instructions/reference/changing-tests.md`](../modules/anvil/instructions/reference/changing-tests.md): Added `ANVIL-NO-SILENT-SKIP` (inconclusive/missing-environment tests), `ANVIL-REPLACED-WITHDRAWN` (testing refused old behavior when replaced), and failure-investigation obligations (`ANVIL-CONTRACT-AUTHORITY`).
- [`modules/anvil/instructions/reference/checking-claims.md`](../modules/anvil/instructions/reference/checking-claims.md): Extended to prose-first claims and runnable small models for order, timing, or scarce-resource checks.
- [`modules/prism/instructions/ui.md`](../modules/prism/instructions/ui.md): Updated to `v0.2 draft`, clarified `PRISM-DEV-UI` (replacing retired `EI-DEV-UI`), multi-renderer clarity, compiler-backed style guards (`PRISM-ENFORCEMENT`), and accessibility checks.
- [`modules/keystone/instructions/code-boundaries.md`](../modules/keystone/instructions/code-boundaries.md): Added `2-hop` pointers to `packaging.md`, `files-and-queries.md`, and relocated `agent-tools.md`; generalized package-management wording, boundary wrappers, contract-first engines, and typed identifiers.
- [`modules/keystone/instructions/reference/agent-tools.md`](../modules/keystone/instructions/reference/agent-tools.md) *(moved from Concord `0.2.0`)*: Owns protocol-independent agent capability contracts (`KEYSTONE-AGENT-TOOLS`) paired with Keystone boundaries.
- [`modules/keystone/instructions/reference/files-and-queries.md`](../modules/keystone/instructions/reference/files-and-queries.md) and [`packaging.md`](../modules/keystone/instructions/reference/packaging.md): Migrated to `KEYSTONE-*` IDs (`KEYSTONE-VERSIONS` single-home version rule and no local-package-source merges).
- [`modules/folio/instructions/documentation.md`](../modules/folio/instructions/documentation.md): Added `FOLIO-CHECK` (CommonMark/GFM link, heading-anchor, and code-path checking), split `FOLIO-CONSOLIDATE` from `FOLIO-PROGRESSIVE`, dropped `DOO` acronym, covered mixed prose/code repos and API contracts, and (`0.2.1`) tightened `FOLIO-TOPICAL` (forbidding numbered/date-keyed ADRs, requiring one topical file per decision updated in place and semantic `<DOMAIN>-<TOPIC>` code tokens where needed) and added `FOLIO-ARCHIVE` (structured archive excluded from active searches).
- [`modules/foundation/instructions/reliable-code.md`](../modules/foundation/instructions/reliable-code.md): Added `2-hop` pointers to `replacing-and-removing.md` and `dev-tools.md`, narrowed catch-all triggers, tightened `FOUNDATION-REFUSE` / `FOUNDATION-ERRORS` / `FOUNDATION-PIPELINE` / `FOUNDATION-WARNINGS`, and stated production rules in the project's own terms.
- [`modules/foundation/instructions/configuration.md`](../modules/foundation/instructions/configuration.md): Clarified security fail-closed reload (`FOUNDATION-CONFIG-RELOAD`), empty/user preferences, and client-shipped configuration.
- [`modules/foundation/instructions/reference/choosing-technology.md`](../modules/foundation/instructions/reference/choosing-technology.md): Ordered CI selection cleanly inside steps (`#134`), added non-speculative timing/slice discipline, and (`0.2.1` `#247`) added headless / non-interactive feasibility checks for repeated external or GUI tools under `FOUNDATION-SELECT`.
- [`modules/foundation/instructions/reference/dev-tools.md`](../modules/foundation/instructions/reference/dev-tools.md) and [`replacing-and-removing.md`](../modules/foundation/instructions/reference/replacing-and-removing.md): Migrated to `FOUNDATION-*` IDs (`FOUNDATION-MIGRATE` backups and reversibility).

## Core (umbrella)

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `PX-INTENT` | `CORE-INTENT` | spec-only |
| `PX-TRACE` | `CORE-TRACE` | spec-only |
| `PX-FAILURE` | `CORE-FAILURE` | spec-only |
| `PX-ENFORCE` | `CORE-ENFORCE` | spec-only |
| `PX-AUTHORITY` | `CORE-AUTHORITY` | instruction |
| `PX-REVISION` | `CORE-REVISION` | instruction |
| `PX-EARLY-DISCIPLINE` | `CORE-EARLY-DISCIPLINE` | spec-only |
| `PX-STEWARDSHIP` | `CORE-STEWARDSHIP` | spec-only |
| `PX-PROPORTIONATE-FORMALISM` | `CORE-PROPORTIONATE-FORMALISM` | spec-only |
| `PX-SETTINGS` | `CORE-SETTINGS` | instruction |
| `PX-FEEDBACK` | `CORE-FEEDBACK` | instruction |
| — *(new)* | `CORE-EXPANSIONS` | instruction |
| — *(new)* | `CORE-ALIGNMENT` | instruction |
| — *(new)* | `CORE-BASELINE` | spec-only |

## Anvil

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `P1` | `ANVIL-INCREMENTAL` | instruction |
| `P2` | `ANVIL-VERIFY-FIRST` | instruction |
| `P3` | `ANVIL-EFFECTIVENESS` | instruction |
| `P4` | `ANVIL-EVIDENCE` | instruction |
| `P5` | `ANVIL-INTEGRITY` | instruction |
| `P6` | `ANVIL-HONESTY` | instruction |
| `P7` | `ANVIL-PROPORTIONALITY` | instruction |
| `P8` | `ANVIL-DEFAULT` | instruction |
| `EXE-STG-1` | `ANVIL-STG-UNDERSTAND` | instruction |
| `EXE-STG-2` | `ANVIL-STG-BASELINE` | instruction |
| `EXE-STG-3` | `ANVIL-STG-DESIGN` | instruction |
| `EXE-STG-4` | `ANVIL-STG-SENSITIVITY` | instruction |
| `EXE-STG-5` | `ANVIL-STG-CONSTRUCT` | instruction |
| `EXE-STG-6` | `ANVIL-STG-VERIFY` | instruction |
| `EXE-STG-7` | `ANVIL-STG-CHALLENGE` | instruction |
| `EXE-STG-8` | `ANVIL-STG-INTEGRITY` | instruction |
| `EXE-STG-9` | `ANVIL-STG-CONCLUDE` | instruction |
| `EXE-GEN-1` | `ANVIL-REPORT-TRUTH` | instruction |
| `EXE-GEN-2` | `ANVIL-SCALE-REUSE` | instruction |
| `EXE-GEN-3` | `ANVIL-EXISTING-BEHAVIOR` | instruction |
| `EXE-GEN-4` | `ANVIL-TASK-AUTHORITY` | instruction |
| `VER-EVD-1` | `ANVIL-EVIDENCE-CONTENT` | instruction |
| `VER-NEG-1` | `ANVIL-CHALLENGE-PLAUSIBLE` | instruction |
| `VER-NEG-2` | `ANVIL-CHALLENGE-SURVIVED` | instruction |
| `VER-ISO-1` | `ANVIL-CHALLENGE-ISOLATED` | instruction |
| `VER-ISO-2` | `ANVIL-CHALLENGE-DISPOSAL` | instruction |
| `VER-RPT-1` | `ANVIL-REPORT-CONTENT` | instruction |
| `EXC-PRO-1` | `ANVIL-EFFORT` | instruction |
| `EXC-SEL-1` | `ANVIL-VALUE-NOT-VOLUME` | instruction |
| `EXC-SEL-2` | `ANVIL-REUSE-VALID` | instruction |
| `EXC-SEL-3` | `ANVIL-BATCHING` | instruction |
| `EXC-SEL-4` | `ANVIL-FOCUSED-BROAD` | instruction |
| `EXC-SEL-5` | `ANVIL-STOPPING-RULE` | instruction |
| `EXC-SEL-6` | `ANVIL-NO-MINIMIZE` | instruction |
| `EXC-JUS-1` | `ANVIL-EXCEPTIONS` | instruction |
| `EXC-OPT-1` | `ANVIL-OPTOUTS` | instruction |
| `CON-VER-1` | `ANVIL-VERSION` | spec-only |
| `CON-ADO-1` | `ANVIL-INSTRUCTIONS` | spec-only |
| `CON-EXE-1` | `ANVIL-CLASSIFY` | spec-only |
| `CON-ENF-1` | `ANVIL-NO-ENFORCEMENT` | spec-only |
| `SE-TDD-1` | `ANVIL-TDD` | instruction |
| `SE-TDD-2` | `ANVIL-RED-BEHAVIOR` | instruction |
| `SE-TDD-3` | `ANVIL-RED-NOT-STUB` | instruction |
| `SE-TDD-4` | `ANVIL-STATIC-GUARANTEES` | instruction |
| `SE-TDD-5` | `ANVIL-BUGS-REFACTORS` | instruction |
| `SE-EFF-1` | `ANVIL-CHALLENGE-MATERIAL` | instruction |
| `SE-EFF-2` | `ANVIL-CHALLENGE-TEMP` | instruction |
| `SE-EFF-3` | `ANVIL-FIXTURE-CONTROL` | instruction |
| `SE-EFF-4` | `ANVIL-LIGHT-ISOLATION` | instruction |
| `SE-EFF-5` | `ANVIL-CONFIRM-RECHALLENGE` | instruction |
| `SE-SEL-1` | `ANVIL-TEST-PURPOSE` | instruction |
| `SE-SEL-2` | `ANVIL-UI-BEHAVIOR` | instruction |
| `SE-SEL-3` | `ANVIL-NO-RITUAL` | instruction |
| `SE-LIF-1` | `ANVIL-FOLLOW-REQUIREMENTS` | instruction |
| `SE-LIF-2` | `ANVIL-SPLIT-MIXED` | instruction |
| `SE-LIF-3` | `ANVIL-REPLACED-WITHDRAWN` | instruction |
| `SE-LIF-4` | `ANVIL-CONTRACT-AUTHORITY` | instruction |
| `SE-LIF-5` | `ANVIL-RESOLVE-AMBIGUITY` | instruction |
| `SE-LIF-6` | `ANVIL-NO-SILENT-SKIP` | instruction |
| `SE-RET-1` | `ANVIL-RETIRE-CRITERIA` | instruction |
| `SE-RET-2` | `ANVIL-RETIRE-PROCEDURE` | instruction |
| `SE-RET-3` | `ANVIL-RETIRE-AUTHORITY` | instruction |
| `SE-INT-1` | `ANVIL-FINAL-BASELINES` | instruction |
| `SE-INT-2` | `ANVIL-PLATFORM-HONESTY` | instruction |
| `SE-REL-1` | `ANVIL-UNRELIABLE-DEFECT` | instruction |
| `SE-ADP-1` | `ANVIL-PROJECT-MECHANISMS` | spec-only |
| — *(new)* | `ANVIL-CHECKS` | instruction |
| — *(new)* | `ANVIL-RESULTS-KEPT` | instruction |
| — *(new)* | `ANVIL-ADDON-PARITY` | spec-only |
| — *(new)* | `ANVIL-ADDON-RECEIPTS` | spec-only |
| — *(new)* | `ANVIL-ADDON-PLATFORMS` | spec-only |
| — *(new)* | `ANVIL-ADDON-INTERACTIVE` | spec-only |

## Prism

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `TSUI-01` | `PRISM-SEMANTIC-CONTRACTS` | instruction |
| `TSUI-02` | `PRISM-BOUNDARIES` | instruction |
| `TSUI-03` | `PRISM-PRIMITIVES` | instruction |
| `TSUI-04` | `PRISM-VARIANTS` | instruction |
| `TSUI-05` | `PRISM-NO-LOCAL-STYLE` | instruction |
| `TSUI-06` | `PRISM-COMPOSITION` | instruction |
| `TSUI-07` | `PRISM-LAYOUT` | instruction |
| `TSUI-08` | `PRISM-A11Y-CONTRACTS` | instruction |
| `TSUI-09` | `PRISM-A11Y-USE` | instruction |
| `TSUI-10` | `PRISM-EXPLICIT-STATE` | instruction |
| `TSUI-11` | `PRISM-INTERACTIONS` | instruction |
| `TSUI-12` | `PRISM-OPERATIONS` | instruction |
| `TSUI-13` | `PRISM-TRANSPORT` | instruction |
| `TSUI-14` | `PRISM-EXTENSIONS` | instruction |
| `TSUI-15` | `PRISM-SCOPE` | spec-only |
| `TSUI-16` | `PRISM-ENFORCEMENT` | instruction |
| `TSUI-17` | `PRISM-VERIFICATION` | instruction |
| `TSUI-18` | `PRISM-DEV-UI` | instruction |
| — *(new)* | `PRISM-NAVIGATION` | instruction |

## Keystone

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `MEA-ENGINE` | `KEYSTONE-ENGINE` | instruction |
| `MEA-DEPENDENCY` | `KEYSTONE-DEPENDENCY` | instruction |
| `MEA-PUBLIC-CONTRACT` | `KEYSTONE-PUBLIC-CONTRACT` | instruction |
| `MEA-BUILD-OR-ADOPT` | `KEYSTONE-BUILD-OR-ADOPT` | instruction |
| `MEA-VERIFY` | `KEYSTONE-VERIFY` | instruction |
| `MEA-PACKAGING` | `KEYSTONE-PACKAGING` | instruction |
| `MEA-EXTRACTION` | `KEYSTONE-EXTRACTION` | instruction |
| `MEA-VERSIONS` | `KEYSTONE-VERSIONS` | instruction |
| `MEA-TYPES` | `KEYSTONE-TYPES` | instruction |
| `MEA-PRESTABLE` | `KEYSTONE-PRESTABLE` | instruction |
| `MEA-CONFIG` | `KEYSTONE-CONFIG` | instruction |
| `MEA-ATTACHMENT` | `KEYSTONE-ATTACHMENT` | instruction |
| `EI-ARTIFACT-TYPES` | `KEYSTONE-ARTIFACT-TYPES` | instruction |
| `EI-TEMPLATE-CONTRACT` | `KEYSTONE-TEMPLATE-CONTRACT` | instruction |
| `EI-TEMPLATE-FILES` | `KEYSTONE-TEMPLATE-FILES` | instruction |
| `EI-ARTIFACT-CHECK` | `KEYSTONE-ARTIFACT-CHECK` | instruction |
| `EI-TYPED-DATA` | `KEYSTONE-TYPED-DATA` | instruction |

## Compass

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `SDP-UNITS` | `COMPASS-UNITS` | instruction |
| `SDP-ROADMAP` | `COMPASS-ROADMAP` | instruction |
| `SDP-DECOMPOSE` | `COMPASS-DECOMPOSE` | instruction |
| `SDP-IDENTITY` | `COMPASS-IDENTITY` | instruction |
| `SDP-PLAN` | `COMPASS-PLAN` | instruction |
| `SDP-GATES` | `COMPASS-GATES` | instruction |
| `SDP-STATE` | `COMPASS-STATE` | instruction |
| `SDP-JOIN` | `CONCORD-JOIN` *(remixed to Concord)* | instruction |
| `SDP-CLOSURE` | `CONCORD-CLOSURE` *(tasks/phases/prose; Concord)* and `COMPASS-STAGE-CLOSURE` *(stages/campaigns; Compass)* | instruction |
| `SDP-WHOLE` | `CONCORD-WHOLE` *(remixed to Concord)* | instruction |
| `SDP-CHECKLIST` | `CONCORD-CHECKLIST` *(remixed to Concord)* | instruction |
| `SDP-READY` | `CONCORD-READY` *(remixed to Concord)* | instruction |
| `SDP-COMPLETE` | `COMPASS-COMPLETE` | instruction |
| `SDP-OBSERVATION` | `CONCORD-OBSERVATION` *(remixed to Concord)* | instruction |
| `SDP-DEFERRED` | `COMPASS-DEFERRED` | instruction |
| `SDP-INDEX` | `COMPASS-INDEX` | instruction |
| `SDP-AUDIT` | `COMPASS-AUDIT` | instruction |
| — *(new)* | `COMPASS-EXPANSIONS` | instruction |
| `SDP-ROUNDS` | `CONCORD-ROUNDS` *(remixed to Concord)* | instruction |
| `SDP-TRACKER-RECORDS` | `COMPASS-TRACKER-RECORDS` | instruction |
| `SDP-TRACKER-STATUS` | `COMPASS-TRACKER-STATUS` | instruction |
| `SDP-TRACKER-HANDOFF` | `COMPASS-TRACKER-HANDOFF` | instruction |
| `SIA-AUD-SCOPE` | `COMPASS-AUD-SCOPE` | instruction |
| `SIA-AUD-INDEPENDENCE` | `CONCORD-REVIEW` *(remixed to Concord)* | instruction |
| `SIA-AUD-CONSTRUCTIVE` | `COMPASS-AUD-CONSTRUCTIVE` | instruction |
| `SIA-AUD-FINDINGS` | `COMPASS-AUD-FINDINGS` | instruction |
| `SIA-AUD-REUSE` | `COMPASS-AUD-REUSE` | instruction |
| `SIA-AUD-CONSOLIDATION` | `COMPASS-AUD-CONSOLIDATION` | instruction |
| — *(new)* | `COMPASS-TRACKER-ACCESS` | instruction |
| — *(new)* | `COMPASS-AUD-STRUCTURE` | instruction |
| — *(new)* | `COMPASS-AUD-PROPOSE` | instruction |

## Folio

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `EKA-RECORD` | `FOLIO-RECORD` | instruction |
| `EKA-SYNC` | `FOLIO-SYNC` | instruction |
| `EKA-REPOSITORY` | `FOLIO-REPOSITORY` | instruction |
| `EKA-CLARITY` | `FOLIO-CLARITY` | instruction |
| `EKA-LINK` | `FOLIO-LINK` | instruction |
| `EKA-INVENTORY` | `FOLIO-INVENTORY` | instruction |
| `EKA-DOMAIN` | `FOLIO-DOMAIN` | instruction |
| `EKA-PROXIMITY` | `FOLIO-PROXIMITY` | instruction |
| `EKA-TOPICAL` | `FOLIO-TOPICAL` | instruction |
| `EKA-PROGRESSIVE` | `FOLIO-PROGRESSIVE` | instruction |
| `EKA-CONSOLIDATE` | `FOLIO-CONSOLIDATE` | instruction |
| `EKA-LANGUAGE` | `FOLIO-LANGUAGE` | instruction |
| `EKA-CHECK` | `FOLIO-CHECK` | instruction |
| — *(new)* | `FOLIO-ARCHIVE` | instruction |
| — *(new)* | `FOLIO-NAME` | instruction |
| — *(new)* | `FOLIO-SPLIT` | instruction |
| — *(new)* | `KEYSTONE-CONTRACT` | instruction |

## Concord

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `AEC-INVOLVEMENT` | `CONCORD-INVOLVEMENT` | instruction |
| `AEC-RECOMMEND` | `CONCORD-RECOMMEND` | instruction |
| `AEC-STEWARD` | `CONCORD-STEWARD` | instruction |
| `AEC-BOUNDS` | `CONCORD-BOUNDS` | instruction |
| `AEC-OUTSIDE` | `CONCORD-OUTSIDE` | instruction |
| `AEC-ABSENCE` | `CONCORD-ABSENCE` | instruction |
| `AEC-DELEGATE` | `CONCORD-DELEGATE` | instruction |
| `AEC-FANOUT` | `CONCORD-FANOUT` | instruction |
| `AEC-COORDINATE` | `CONCORD-COORDINATE` | instruction |
| `AEC-CHANGES` | `CONCORD-CHANGES` | instruction |
| `AEC-REWRITE` | `CONCORD-REWRITE` | instruction |
| `AEC-DELIVER` | `CONCORD-DELIVER` | instruction |
| `AEC-MERGE` | `CONCORD-MERGE` | instruction |
| `AEC-PUBLIC` | `CONCORD-PUBLIC` | instruction |
| `AEC-STUCK` | `CONCORD-STUCK` | instruction |
| `AEC-SWEEP` | `CONCORD-SWEEP` | instruction |
| `AEC-CONSULTATION-STYLE` | `CONCORD-CONSULTATION-STYLE` | spec-only |
| `AEC-TOOL` | `KEYSTONE-AGENT-TOOLS` *(remixed to Keystone)* | instruction |
| — *(new)* | `CONCORD-CANDOR` | instruction |
| — *(new)* | `CONCORD-EXCEPTION` | instruction |
| — *(new)* | `CONCORD-REVIEW-FIX` | instruction |

## Foundation

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `EI-REPRODUCE` | `FOUNDATION-REPRODUCE` | instruction |
| `EI-OPERATE` | `FOUNDATION-OPERATE` | instruction |
| `EI-ROBUST` | `FOUNDATION-ROBUST` | instruction |
| `EI-TRUST` | `FOUNDATION-TRUST` | instruction |
| `EI-REFUSE` | `FOUNDATION-REFUSE` | instruction |
| `EI-TEST-DATA` | `FOUNDATION-TEST-DATA` | instruction |
| `EI-ERRORS` | `FOUNDATION-ERRORS` | instruction |
| `EI-CONSOLE` | `FOUNDATION-CONSOLE` | instruction |
| `EI-DEV-IDENTITY` | `FOUNDATION-DEV-IDENTITY` | instruction |
| `EI-RECOVERY` | `FOUNDATION-RECOVERY` | instruction |
| `EI-WARNINGS` | `FOUNDATION-WARNINGS` | instruction |
| `EI-PIPELINE` | `FOUNDATION-PIPELINE` | instruction |
| `EI-CONFIG-AUTHORITY` | `FOUNDATION-CONFIG-AUTHORITY` | instruction |
| `EI-CONFIG-BIND` | `FOUNDATION-CONFIG-BIND` | instruction |
| `EI-CONFIG-TARGET` | `FOUNDATION-CONFIG-TARGET` | instruction |
| `EI-CONFIG-VALUES` | `FOUNDATION-CONFIG-VALUES` | instruction |
| `EI-CONFIG-RELOAD` | `FOUNDATION-CONFIG-RELOAD` | instruction |
| `EI-CONFIG-ENGINE` | `FOUNDATION-CONFIG-ENGINE` | instruction |
| `EI-SELECT` | `FOUNDATION-SELECT` | instruction |
| `EI-VERSION` | `FOUNDATION-VERSION` | instruction |
| `EI-RECORD` | `FOUNDATION-RECORD` | instruction |
| `EI-CONVENTIONAL` | `FOUNDATION-CONVENTIONAL` | instruction |
| `EI-PREMIUM` | `FOUNDATION-PREMIUM` | instruction |
| `EI-OPEN` | `FOUNDATION-OPEN` | instruction |
| `EI-PRICE` | `FOUNDATION-PRICE` | instruction |
| `EI-CONSULT` | `FOUNDATION-CONSULT` | instruction |
| `EI-TIMING` | `FOUNDATION-TIMING` | instruction |
| `EI-ANTICIPATE` | `FOUNDATION-ANTICIPATE` | instruction |
| `EI-SLICE` | `FOUNDATION-SLICE` | instruction |
| `EI-TEMP` | `FOUNDATION-TEMP` | instruction |
| `EI-PRESERVE` | `FOUNDATION-PRESERVE` | instruction |
| `EI-MIGRATE` | `FOUNDATION-MIGRATE` | instruction |
| `EI-ARCHIVE` | `FOUNDATION-ARCHIVE` | instruction |
| `EI-CULL` | `FOUNDATION-CULL` | instruction |
| `EI-RETIRE` | `FOUNDATION-RETIRE` | instruction |
| `EI-DEV-UI (retired 2026-12-12)` | `PRISM-DEV-UI` | retired |

## Invariant

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `SIA-STRUCTURE` | `INVARIANT-STRUCTURE` | instruction |
| `SIA-MEANING` | `INVARIANT-MEANING` | instruction |
| `SIA-COMPOSITION` | `INVARIANT-COMPOSITION` | instruction |
| `SIA-EVOLUTION` | `INVARIANT-EVOLUTION` | instruction |
| `SIA-TRANSMISSION` | `INVARIANT-TRANSMISSION` | instruction |
| `SIA-CLASSIFY` | `INVARIANT-CLASSIFY` | instruction |
| — *(new)* | `INVARIANT-IDENTITY` | instruction |
| `SIA-BOUNDARY` | `INVARIANT-BOUNDARY` | instruction |
| `SIA-FRICTION` | `INVARIANT-FRICTION` | instruction |
| `SIA-FEEDBACK` | `INVARIANT-FEEDBACK` | instruction |
| — *(new)* | `INVARIANT-IN-USE` | instruction |
| — *(new)* | `INVARIANT-LOADING` | instruction |
| — *(new)* | `INVARIANT-RELOAD` | instruction |
| `SIA-DECLARE` | `INVARIANT-DECLARE` | spec-only |
| `SIA-INS-EXTRACT` | `INVARIANT-INS-EXTRACT` | instruction |
| `SIA-INS-PLACE` | `INVARIANT-INS-PLACE` | instruction |
| `SIA-INS-TRACE` | `INVARIANT-INS-TRACE` | instruction |
| `SIA-INS-COMPOSE` | `INVARIANT-INS-COMPOSE` | instruction |
| `SIA-INS-AUDIENCE` | `INVARIANT-INS-AUDIENCE` | instruction |
| `SIA-INS-VERIFY` | `INVARIANT-INS-VERIFY` | instruction |
