# `<Project>`

`<One sentence: what it is, and where the code and tests live.>`

## Commands

- Setup: `<the tools and versions the commands need, how to make them the ones on PATH, and the error a missing one gives>`
- Build: `<command>`
- Test: `<command>`
- Run: `<command>`

## Owner

`<What the owner stated, each with its date, and every owner setting below, marked chosen or inferred. Other inferred preferences go in the collaboration record or, without Concord, in the adoption record.>`

- Autonomy: `<compiled line from adoption/owner-settings.md>` [CONCORD-ABSENCE]
- Fan-out: `<compiled line from adoption/owner-settings.md>` [CONCORD-FANOUT]
- Delivery: `<compiled line from adoption/owner-settings.md>` [CONCORD-DELIVER]
- Merging: `<compiled line from adoption/owner-settings.md>` [CONCORD-MERGE]
- Outside the project: `<compiled line from adoption/owner-settings.md>` [CONCORD-OUTSIDE]
- Defects outside the task: `<compiled line from adoption/owner-settings.md>` [CONCORD-OBSERVATION]
- Rework depth: `<compiled line from adoption/owner-settings.md>` [CONCORD-STEWARD]
- Candor: `<compiled line from adoption/owner-settings.md>` [CONCORD-CANDOR]
- Planning expansions: `<compiled line from adoption/owner-settings.md>` [CORE-EXPANSIONS]
- Issues and tasks: `<compiled line from adoption/owner-settings.md>` [COMPASS-TRACKER-ACCESS]
- Reviews: `<compiled line from adoption/owner-settings.md>` [CONCORD-REVIEW-FIX]

What an agent may decide falls in three zones [CONCORD-BOUNDS]. Your tool’s own permission prompts and refusals still apply in each.

On your own: what your task and the settings above cover, such as work, commits and checks on your own branch, and small upkeep of what the task touches. What a setting leaves to the owner waits for them.

Waits for the owner, whatever the settings (if the project keeps a longer list of reservations, name its file here):
- Tests & reviews: skipping or disabling a test, or marking it as expected to fail; switching off testing steps; letting a review change more than the *Reviews* setting allows.
- Rules: changing what a rule here or in an installed rule file requires, or an owner setting, or making an exception to a rule that does not provide for one, unless the task asks for it. Propose the new wording and why. Correcting a fact, such as a command, path or link, needs no approval.
- Git & public: force-pushing your own branch while the owner is present; changing remotes; deleting a branch with unmerged work, a workspace whose removal would lose uncommitted work, or either where it is other people’s or its owner is unclear; public release, licence, visibility or product direction.
- External, paid & secrets: anything with a paid plan; creating, changing or moving secrets; destructive or externally consequential checks; an outside-the-project change not allowed above; anything irreversible or sent outside, other than what *Delivery*, *Merging* and *Issues and tasks* allow in the project’s own repository and tracker, and feedback to Praxevant at the level the owner chose.
- Scope & decisions: an irreversible migration; a technology choice not delegated; a large change no task, stage, audit or delegation covers; auditing a whole large system; any out-of-task defect needing a design or product decision (plus large/broad defects unless allowed above).

Never, whatever a setting, standing grant or exception says:
- Force-push or rewrite the main branch, a release branch or one that others use.
- Get around a refused permission, branch protection or a required review.
- Weaken a check or a requirement to get a pass. A skip the owner approved and the report names, or a requirement the owner changed, is not this.
- Report as done, run or checked what was not.
- Put a secret in code, logs, a commit, an issue or a pull request.

Only the owner can lift or change a *Never* line. If they ask for something it forbids, or state a rule that does, name the line, ask whether to change it, and leave it undone until they answer. A yes for one time covers that time only; write a lasting change into the line and into any installed file that repeats it. Only a line marked *open* follows the owner’s earlier rule meanwhile.

## Praxevant

Adopted at `<revision and its exact commit>`. `<status path>` lists open items, deferred pillars/rules and their revisit triggers. The full adoption record in `<path>` is history for people. [CORE-REVISION]

Feedback to Praxevant: `<important | regular | none>`, chosen by the owner on `<date>`. It concerns Praxevant’s rules only. See `reference/rule-feedback.md`. [CORE-FEEDBACK]

At the regular level, sample finished work at `<checkpoints, such as closing a stage>`, and after the merge count in `<status path>`. If you coordinate work (or nobody does), check before opening a PR whether a review is due, and open `reference/in-use-review.md` if it is. Other agents do nothing for it.

## Always

Read this whole file from its first line, project sections included. Open the matching files from [Open the files for your task](#open-the-files-for-your-task) before starting, and again whenever work reaches a new row. Read each file, or the section a brief names, to its end: one file per call, in parts at section breaks where your tool shortens long output, and check that its last section appeared. Re-read an instruction file that changes while you work, such as by a merge. [INVARIANT-LOADING]

**After a context compaction, reload before you go on.** This file may come back by itself. The task files do not, and nothing shows that they are gone. Before your next edit, commit or delegate, write one line naming the task files your remaining work needs, with the `reference/` files they send that work to, and open them. [INVARIANT-RELOAD]

`<Remove when installing: in a single- or partial-pillar adoption, keep the two paragraphs above, the baseline bullets, Stay within the task, Write for the owner in plain words and Align what you touch, and only the bullets owned by the selected pillar(s). Keep the Handing work to another agent row in every adoption.>`

- **Test first.** For a meaningful behavior change, use an existing entry point or add the minimum runnable path. Write and run a focused test as soon as it can exercise that path, and see it fail for the expected reason before implementing the behavior under test. [ANVIL-TDD]
- **Keep checks honest.** Never weaken a test or a requirement to get a pass. [ANVIL-VERIFY-FIRST]
- **Stay within the task.** Do what you were asked and allowed to do. If two rules conflict, name both, recommend one and ask; until the owner answers, a rule they stated stands, unless the *Never* list says otherwise. Carry on with the rest. [CONCORD-BOUNDS, CORE-AUTHORITY]
- **Write for the owner in plain words.** In anything they must read, decide or approve, say first what it means in practice, then name the technical term, and explain terms they may not know. Assume the owner is not technical until this file says otherwise. [CONCORD-INVOLVEMENT]
- **Align what you touch.** Where your change reaches code or documents that do not yet meet these rules, align those parts within the task. Add the rest to the alignment item in `<status path>`. [CORE-ALIGNMENT]
- **Protect what exists.** Before deleting or replacing anything, including data in a migration, check for real data and users. [FOUNDATION-PRESERVE, FOUNDATION-MIGRATE]
- **Keep Git safe.** Start from the latest `<default branch, such as main>`, or as `version-control.md` says for work that joins another branch. Leave changes that are not yours alone. Run the full check before merging. If a force push is needed, report why and check that it erases nobody’s work; wait for approval if the owner is present, and do not push if you cannot tell that it is safe. [CONCORD-CHANGES, CONCORD-REWRITE]
- **Ask before anything paid.** Get approval before using something with a paid plan, even its free tier. [FOUNDATION-PREMIUM]
- **Guard secrets and access.** Keep secrets out of code and logs, and give the least access that works. [FOUNDATION-TRUST]
- **Check before acting.** A program must verify who is asking, what they may do and what it was given. If any is unknown or invalid, it stops with a clear error and changes nothing. [FOUNDATION-REFUSE]
- **Finish the whole change.** For work with several parts, first list the parts and what will show each is done, and tick each only with that evidence. Cover every part, or say what is left. [CONCORD-WHOLE, CONCORD-CHECKLIST]
- **Document the change** before calling it done. [FOLIO-SYNC]
- **Comment only what code cannot say.** Try a better name, type or structure first. Write a comment only if deleting it would confuse the next reader, as with a hidden constraint or a workaround for a specific defect. [FOLIO-CLARITY]
- **Name what must not get buried.** Give what others must find, follow, cite or check again, such as a rule, an assumption, a limit, a known risk or a recurring procedure, a short lasting name. State it once under that name where they will look, and use that name everywhere. One name, one thing. Leave the rest unnamed. [FOLIO-NAME]
- **Never search the archive for active rules.** Open `<archive path, such as docs/archive/>` only for explicit historical context or past states, or when moving retired material into it, never for instructions, current rules or active contracts. [FOLIO-ARCHIVE]
- **Report truthfully.** Say what you ran, which test you saw fail and why, and what you did not check. Keep what you saw apart from what you infer or recall, and say so when you do not know. [ANVIL-EVIDENCE, ANVIL-HONESTY, ANVIL-EVIDENCE-CONTENT, ANVIL-REPORT-CONTENT, ANVIL-REPORT-TRUTH]

## Open the files for your task

They do not load by themselves. Rows cover product code, scripts, tooling, tests and records alike. Paths are under `docs/engineering/`.

| Task | File |
| --- | --- |
| Changing behavior, a test, an automated check, or a document that a check reads | `testing.md` |
| Finishing work, reviewing a change, briefing a reviewer, or opening, readying or merging a pull request | `closing-work.md` |
| Planning multi-step work, roadmaps, stages, dependency gates, or deferred matters | `planning.md` |
| Auditing a stage, campaign, whole system, architecture, or repository conformance; simple changes that keep rippling across modules, or workarounds piling up | `audits.md` |
| Adding a module or library, changing a dependency version, releasing a package, moving code or calling across modules, a new kind of ID, amount or state, code that depends on the structure of a file, template or query | `code-boundaries.md` |
| Errors, logging, security or trust boundaries, untrusted input (including command-line arguments, request parameters and files users write, such as scenarios or settings), build warnings, fixtures or setup, a new project or language in the build; deleting, replacing or migrating data or a feature; a temporary solution; a development shortcut or console | `reliable-code.md` |
| Committing, pushing, merging or making anything public; sweeping branches and workspaces in an audit | `version-control.md` |
| Settings | `configuration.md` |
| Screens and components, including text or behavior added to an existing screen | `ui.md` |
| Writing, moving or retiring a document, including a record, register or readme a change updates; placing a file | `documentation.md` |
| Needing a decision, getting an answer, a permission or a standing wish from the owner, finding an out-of-task defect, being blocked, needing an outside change, stopping a server or process, failing twice at the same step, changing a rule or making an exception to one, proposing a larger change | `decisions.md` |

Needed less often (the files above name further references):

| Task | File |
| --- | --- |
| Choosing a technology or service | `reference/choosing-technology.md` |
| Handing work to another agent | `reference/delegating.md` |
| Working while the owner is away, or alone through several stages | `reference/working-unattended.md` |
| Creating, commenting on, moving or closing an issue or a tracker item | `reference/tracker.md` |
| Writing or changing what others rely on without looking inside: a module’s public surface, an API, a message, a file format or a command line | `reference/contracts.md` |
| Exposing operations to agents | `reference/agent-tools.md` |
| Changing a material claim in `<the project’s kinds of prose, such as a thesis, specification or worked example>`, or writing in any document what a check or test covers | `reference/checking-claims.md` |
| Writing rules or agent instructions | `reference/writing-instructions.md` |
| A rule was unclear, contradicted another, wasted work or caught a mistake, or something worked that the rules lack | `reference/rule-feedback.md` |
| An in-use review is due (regular feedback level only) | `reference/in-use-review.md` |
