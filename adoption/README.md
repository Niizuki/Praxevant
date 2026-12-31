# Adopt Praxevant

Give an agent Praxevant, a target repository, and the scope to adopt. Treat adoption as a setup session: compile the selected pillars into durable, version-controlled instructions (`AGENTS.md` and task-scoped files) so future sessions work from the target checkout alone, independent of chat history, agent memory, or access to Praxevant.

> Adopt Praxevant in this project. Install the selected pillars in the project's existing agent instructions and verify that a fresh agent can find and use them.

An explicit adoption request starts immediately within granted scope; an unqualified request covers every applicable pillar. *Adopting* writes down the instructions and prepares the pillars as directives, and changes nothing else except the local rules and decisions it replaces; *implementing* Praxevant, the work that aligns the project with the pillars, follows in later runs ([alignment](#alignment), `CORE-ALIGNMENT`). Ask only the [essential questions](#questions-for-the-owner), together early in one short batch — the **only** point at which adoption waits for the owner — and install everything else at its default, which the owner changes afterwards. Never stop to ask which pillars to adopt or how to settle a conflict: record questions with a recommendation, adopt unaffected parts, and leave affected claims open (`CORE-AUTHORITY`). Record setup that code, CI, configuration or existing documents need in the alignment item, with the rule it serves. Requests to evaluate or audit authorize examination only; [updates](#updating-an-existing-adoption) compare recorded pins against new sources before editing. Always double-check before finishing unless the change is tiny and certain.

## Pace

Adoption is slow, deliberate setup — never compress or skip steps to save tokens or turns, and let only the owner narrow scope (such as [light adoption](#light-adoption)). Trials consistently showed that reading each specification in full finds issues that skimming installed files misses.

- Work **one pillar at a time**, completing both its general checklist and its own checklist before opening the next pillar. When adopting from both sets, work through selected [**Agent OS Kernel**](../specification.md#two-sets) pillars first (`Concord` → `Compass` → `Invariant`) before **Engineering Pillars**, so authority, standing settings, and review/closure rules are active before technical sweeps.
- Work sequentially as one agent and obey `CONCORD-FANOUT` (one subagent at a time by default — unbounded parallel bursts burn quotas without finding more).
- Read each full specification (or light-adoption core files) plus relevant target code, configs, and history before writing.
- Tick an item only with direct observed evidence (command output, file and line); unticked evidence means unknown. Mark impossible or prohibitively costly items *unexercised* with the reason.
- Perform a final verification pass across every checklist before closing.

## Questions for the owner

Install everything at its default and let the owner change what they want afterwards: ask only what no default may settle. Two lists govern this ([CORE-BASELINE](../specification.md#baseline-and-essential-questions)): the **essential questions** below are all an adoption asks, and the **baseline** is what every adoption installs without asking, whichever pillars it selects: every owner setting and the three decision zones they work within, the primary rules *Stay within the task*, *Write for the owner in plain words* and *Align what you touch*, the main file’s two paragraphs on reading and reloading instruction files, and the delegating reference with its main-file row, even without Concord. Warn in a sentence that adoption takes a while. After a brief survey of existing rules, owner preferences, topology, remotes, CI, paid services, interfaces, trackers and outside build needs, ask **once, in one short batch**:

1. **Feedback to Praxevant `[CORE-FEEDBACK]`**, in every adoption whichever pillars are selected, in the words of the [feedback guide](../modules/invariant/feedback.md#asking-the-owner). It sends text outside the project, so only the owner can allow it; without an answer, send none. Skip it where [the owner’s own defaults](owner-settings.md#your-own-defaults-for-every-project) name a level.
2. **A conflict that blocks most of the adoption**, only where the survey finds one. Record any other conflict with a recommendation, adopt the unaffected parts and leave the affected claims open (`CORE-AUTHORITY`).
3. **Adopt only, or also implement?**, only where the request asks to implement Praxevant or its pillars. Presume it means adopt, and ask whether to also start implementing and aligning now (`CORE-ALIGNMENT`). Without an answer, adopt only.

Wait once for the answers, or carry on under the defaults where your harness runs asynchronously, and restate each answer at its exact recorded scope (`CONCORD-BOUNDS`). Everything else takes the default in its table without asking: every [owner setting](owner-settings.md) (`[CORE-SETTINGS]`), installed in every adoption whichever pillars it adopts, and each adopted pillar's decisions below. Take each default from [the owner’s own defaults](owner-settings.md#your-own-defaults-for-every-project) where they have that file, otherwise from its table — the *Without an answer* column or the setting marked default — and never one that approves, grants or authorizes what the table leaves unapproved, such as a paid product in use. Compile defaults marked *inferred* with the date. An answer the owner gives anyway, in the request or later, is recorded as *chosen*. End the final report with one short list of every owner setting and every pillar decision taken at its default, each with what was installed, whether it was chosen or inferred, the alternatives the owner could choose instead, and how to change it, in plain words an owner who is not technical understands ([owner settings](owner-settings.md)); keep the same list in the adoption record, and do not queue them in `status.md`. Never ask which pillars to adopt: an unqualified request covers every applicable one, and the owner removes what they do not want. Setup the pillars call for, such as a CI check, a frontend library or an outside install (`[CONCORD-OUTSIDE]`), goes into the [alignment item](#alignment), not into a question, and the final report summarizes in plain words, pillar by pillar, what was adopted and what alignment would involve. Headless runs put the batch at the top of the final report.

| Set | Pillar | Its decisions and defaults |
| --- | --- | --- |
| Kernel | Concord | [Familiarity, involvement and limits](../modules/concord/adopt/README.md#questions-for-the-owner) |
| Kernel | Compass | [None of its own](../modules/compass/adopt/README.md#questions-for-the-owner) |
| Kernel | Invariant | [Universal feedback question and in-use evaluation checkpoints](../modules/invariant/adopt/README.md#questions-for-the-owner) |
| Engineering | Anvil | [None of its own](../modules/anvil/adopt/README.md#questions-for-the-owner) |
| Engineering | Prism | [The look the owner wants](../modules/prism/adopt/README.md#questions-for-the-owner) |
| Engineering | Keystone | [None of its own](../modules/keystone/adopt/README.md#questions-for-the-owner) |
| Engineering | Folio | [None of its own](../modules/folio/adopt/README.md#questions-for-the-owner) |
| Engineering | Foundation | [Where checks run, and approval of paid products in use](../modules/foundation/adopt/README.md#questions-for-the-owner) |

## Light adoption

Only when the owner explicitly asks for it (a bare request stays a full adoption):

- **Always run:** Template primary setup with the baseline, the essential questions, rule-by-rule comparison against existing instructions, `status.md`, and the closing double-check.
- **Install only core files:** For each light pillar, read its `adopt/` guide and install only the files listed under *Light adoption*, skipping full spec reads and *Check the project* sweeps.
- **Record exclusions honestly:** Mark omitted rules *excluded* (`"light adoption, until a full adoption is asked for"`) and flag any omitted Foundational rule as a conformance gap with its trigger in `status.md`. State verified scope accurately.

| Set | Pillar | Its core |
| --- | --- | --- |
| Kernel | Concord | [Decisions, Closing work, and Git and publishing](../modules/concord/adopt/README.md#light-adoption) |
| Kernel | Compass | [Planning](../modules/compass/adopt/README.md#light-adoption) |
| Kernel | Invariant | [Writing rules and feedback on rules](../modules/invariant/adopt/README.md#light-adoption) |
| Engineering | Anvil | [Testing](../modules/anvil/adopt/README.md#light-adoption) |
| Engineering | Prism | [User interface](../modules/prism/adopt/README.md#light-adoption) |
| Engineering | Keystone | [Code boundaries and Contracts](../modules/keystone/adopt/README.md#light-adoption) |
| Engineering | Folio | [Documentation](../modules/folio/adopt/README.md#light-adoption) |
| Engineering | Foundation | [Reliable code](../modules/foundation/adopt/README.md#light-adoption) |

## Procedure

1. **Decide topology first.** Inspect layout, ownership, releasability, visibility, and CI; pick and record existing layout, modular monorepo, or coordinated repos.
2. **Discover context and ask the question batch.** Read code, configs, local rules, preservation obligations, verification paths, and owner preferences. Run the brief survey and ask the [essential questions](#questions-for-the-owner); install every owner setting, whichever pillars are adopted, and every pillar decision at its default, marked *inferred* (`CORE-SETTINGS`, `CORE-EXPANSIONS`). Send zero feedback before approval. `[CORE-INTENT, CORE-TRACE, CORE-SETTINGS, CORE-FEEDBACK, CORE-EXPANSIONS]`
3. **Resolve profile and compare existing rules.** Work through every pillar ([Deciding each pillar](#deciding-each-pillar)), resolving prerequisites, active rules vs candidates, inapplicable scopes, and Opinionated default groups. Compare every installed rule clause-by-clause against local rules, preserving stricter local rules and escalating genuine conflicts (`CORE-AUTHORITY`) rather than silently choosing one. A stated rule that answers an [owner setting](owner-settings.md), such as pushing straight to the main branch, is the owner's choice for that setting: compile it in their words, marked *chosen* with its date, not as a conflict with the default. In any other conflict the owner's rule stays in force until they decide: install it as the rule to follow, name the Praxevant rule beside it as open, and put both with your recommendation in `status.md`.
4. **Install persistent instructions.** Build `AGENTS.md` from [the project template](templates/project-instructions.md):
   - Keep the Core Kernel, every owner setting compiled to a verbatim single line from [`owner-settings.md`](owner-settings.md), and the primary bullets of the selected pillar(s).
   - Work through each selected pillar’s `adopt/` decision table, `general-checklist.md`, and `checklist.md`. Keep exact Praxevant wording and rule IDs unless the owner grants a local clearer wording that loses no obligation (record ID + reason as a deviation); where a local rule duplicates clauses, keep one statement after checking clause parity.
   - Keep `AGENTS.md` near its rank (`INVARIANT-INS-AUDIENCE`): place primary rules and task tables ahead of existing project sections, move reference detail into `reference/` files (`2-hop routing` via secondary files), match the template’s length, and prune unused waits-for-the-owner items, but nothing from the *never* list. Where a rule the owner stated conflicts with a *never* line, write beside that line *open: the owner’s rule of `<date>` stands until they decide*. Where an existing repository’s layout or decision logs differ from Praxevant’s, record them for [alignment](#alignment) rather than moving them now.
   - Update local decisions the adoption itself supersedes or answers in place (or move retired snapshots to the structured archive with a link to their successor), and populate the [adoption record](templates/adoption-record.md) plus live [`status.md`](templates/adoption-record.md#status-file) with rule [statuses](templates/adoption-record.md#statuses) and exact commit pin (`CORE-REVISION`).
5. **Record the alignment item.** Record setup that needs code, CI, configuration or document changes in the [alignment item](#alignment), each with the rule it serves and its status unmet, and propose optional [harness adapters](#harness-adapters-optional) there. Only where the owner asked to implement, start that work after adoption; where Foundation code or infrastructure work is part of it, write [technology decision records](../modules/foundation/templates/technology-decision.md) and apply [timing, slice, and preservation rules](../modules/foundation/technology-selection.md#timing-and-scaffolding) (`CORE-FAILURE`, `CORE-ENFORCE`, `CORE-EARLY-DISCIPLINE`, `CORE-STEWARDSHIP`, `CORE-PROPORTIONATE-FORMALISM`).
6. **Exercise behavior and test clean loading.** Run each pillar’s *Check the project* steps (or light-core steps); their findings are the alignment evaluation, so the alignment item becomes the alignment task honoring `CONCORD-OUTSIDE` and keeping scratch work in the system temp folder. Verify representative cases including a conflict and boundary case. When possible, start a **new fresh session** (not a subagent, per [`INVARIANT-INS-VERIFY`](../modules/invariant/instructions.md#behavioral-verification)) in the adopted checkout on an invented multi-row task (covering commits/merges/delegation): test auto-loading with tools disabled (or ask about a rule first before any tool call), and read its tool calls from transcripts to confirm it opens secondary files as work reaches new rows. If no new session can start, including when the harness refuses to start one, walk through yourself, record both limits as unknown, and give the owner the launch command; a subagent given only the invented task and told to read every instruction file from disk gives interim evidence, marked as such.
7. **Close, double-check, and start evaluation.** Re-verify every checklist tick against its evidence, then run an independent falsification check unless the update is trivial and certain:
   - Within `CONCORD-FANOUT`, brief a fresh reviewer (or self-check from disk and disclose the limit when fan-out is `none` or the worker/harness cannot spawn a fresh reviewer) to falsify: all selected rules installed verbatim or statused, owner answers recorded at stated scope, waits-for-owner matches installed files, zero dead file pointers, and every tick backed by evidence.
   - Save the dated, scoped review, route unresolved work cleanly, run [`compare_installed.py`](../modules/invariant/tools/compare_installed.py) (with `--deviations`, plus `--ignore-placeholders`, `--normalize-spelling`, or `--id-coverage` as needed; note `--ignore-placeholders` still verifies surrounding static text around placeholders, `--deviations` ignores `#` comment lines, and Decision Table replacements/omissions such as `PRISM-DEV-UI` or omitted `reference/tracker.md` pointers and stricter local rules belong in `--deviations` with `#` rationale comments rather than placeholder suppression, and each instruction file of the project’s own is listed there as `<relpath>:own file`) to verify zero unrecorded drift, and record the start of regular [`in-use evaluation`](../modules/invariant/feedback.md#in-use-evaluation) when chosen.
   - Commit the finished adoption, and push it or open its pull request, as the installed *Delivery* setting says for any finished work. The request to adopt covers it, so do not ask first.
8. **Reload from disk.** Before continuing in the same session, re-read the updated `AGENTS.md` and next task files from disk, and instruct any subagents you launch afterward to read the target checkout’s `AGENTS.md` from disk (`INVARIANT-TRANSMISSION`).

## Updating an existing adoption

An update brings a project's installed files to a later Praxevant revision and keeps everything that is the project's own. The [update tool](../modules/invariant/tools/update_installed.py) applies each upstream change that fits cleanly, keeps the project's filled-in values and its own text, and lists what it leaves for you. Your work is that list, not the whole diff. It needs Python 3.10, Git and a clone of Praxevant that holds both the project's revision and the target.

1. **Read what changed.** Read the [changelog](../CHANGELOG.md) and the [normative deltas](../docs/id-migration.md#normative-deltas-by-instruction-file) between the two revisions. Work in a branch with nothing uncommitted, so that the tool's changes can be read and undone on their own.
2. **Have a manifest.** `docs/adoption/praxevant.json` names the revision each pillar and the main file were last synced to. Where the project has none, write it once: `python <praxevant>/modules/invariant/tools/update_installed.py init --praxevant <praxevant> --main AGENTS.md --installed docs/engineering --revision <pinned revision>`, with `--deviations <file>` where the project keeps one, and check that the pillars it found are those in the adoption record. The adoption record stays the authority; the manifest only spares the next update the search.
3. **Plan, then apply.** Run `plan --praxevant <praxevant> --to <target>`, which writes nothing, and read its report. Then run `apply` with the same options and `--record <new file>`, which drafts the dated update section for the adoption record. To update only some pillars, name them with `--pillars`, adding `--main` to bring the main file along; the others keep their revision, in the manifest and in the record.
4. **Resolve what was left**, each item against the target's text, because the recorded revision has already moved:
   - Keep what is settled: the owner's rulings, *chosen* and *inferred* markers as written, exclusions, stricter local rules, recorded deviations and frozen history, apart from marker wording the normative deltas retire. A rule upstream changed that the project had removed or reworded on purpose stays as the project has it, unless the change answers the reason. Never let a project's text disappear without saying where it went.
   - Install each new [owner setting](owner-settings.md) with what the project already decided, after searching its main file, task files, policies and adoption record for a rule or ruling the setting covers. Only where there is none, use the default, or the [owner's own default](owner-settings.md#your-own-defaults-for-every-project). Install the files and [baseline](../specification.md#baseline-and-essential-questions) items the report lists as new and the project's pillars call for.
   - Apply the file moves the normative deltas name in Kernel-first order (**Concord** → **Compass** → **Invariant**, then the **Engineering Pillars**), with every link, path in backticks, index entry and task-table row that points to them.
   - Replace retired rule IDs in the records with the [identifier migration map](../docs/id-migration.md), whose `Scope` column says which belong in installed files. The tool changes only installed files.
   - Add the new rules the project does not yet meet to the [alignment item](#alignment).
   - Compare the main file's length with the limit in [Writing rules and agent instructions](../modules/invariant/instructions/reference/writing-instructions.md). Past it, propose what to shorten, merge or move in the report, and drop nothing to fit (`INVARIANT-INS-AUDIENCE`).
5. **Verify.** Run [`compare_installed.py --manifest`](../modules/invariant/tools/compare_installed.py) with `--ignore-placeholders`, and once more with `--id-coverage`, until neither reports an unrecorded difference, then the project's own checks. Where one recognizes rule IDs by their shape, prove that it still fails on an invented ID. Read `AGENTS.md` and the changed files again from disk (`INVARIANT-TRANSMISSION`).
6. **Review in proportion.** Where the tool left nothing, or only new settings and version lines, read its diff yourself. Where you resolved conflicts or changed the project's own text, have a fresh reviewer try to falsify that nothing of the project's was lost and that each item left was resolved as the target says, as [step 7](#procedure) describes. Append the update section to the adoption record, supersede the earlier pin only where it changed, and tell the owner in plain words what changed for them, with each new setting and how to change it. Commit and deliver the update as the project's *Delivery* setting says.

Without Python or a clone holding both revisions, do the same by hand from the upstream diff, `git diff <pinned>..<target> -- modules adoption`, and record that the update was made without the tool.

### Update checklist

Copy this short checklist into the dated update section of the project’s adoption record:

- [ ] Read the changelog and normative deltas between the two revisions.
- [ ] Manifest present, and its pillars and revisions match the adoption record.
- [ ] `plan` read before `apply`; every item left for the agent resolved or recorded, with nothing of the project's own lost.
- [ ] New owner settings and baseline items installed and listed for the owner; moved files and retired IDs followed through links, indexes and records.
- [ ] New rules the project does not meet are in the [alignment item](#alignment).
- [ ] `compare_installed.py --manifest` reports no unrecorded difference, the project's checks pass, and changed files were read again from disk.
- [ ] Reviewed in proportion to what was left, with the limit stated where no fresh reviewer ran.

## Deciding each pillar

Standard scopes are **full Praxevant**, the **Agent OS Kernel only**, or **selected Engineering Pillars** alongside individual pillar selection. Record every pillar’s verdict in the adoption record and final report:

| Set | Pillar | Decision | Decided by | Reason | Left open | Revisit when |
| --- | --- | --- | --- | --- | --- | --- |

- **Decision:** *adopted*, *limited* (name scope), *deferred*, *excluded*, or *outside requested scope* (separate **Decided by** owner vs recommendation).
- **Never skip on assumption:** Before calling a pillar redundant, run its *Check the project* steps — rule comparisons miss real gaps.
- **Compare now vs later** for deferred/limited pillars: name commitments that raise retrofit cost (callers, screens, saved files, contributors, public contracts) and recommend small non-speculative setup steps where warranted, awaiting owner approval.
- Persist every partial/deferred/excluded pillar with revision, status, trade-off, owner, and concrete revisit trigger in `status.md`. If read-only/advice-only, return the draft record and destination path.

## Repositories whose main artifact is prose

When a repo exists primarily for a spec, thesis, or design doc (with supporting code in mixed repos under the software-engineering profile):

- **Folio:** Name authoritative texts and dependent summaries/examples/guides in `documentation.md`.
- **Anvil:** Install [Checking claims in prose](../modules/anvil/instructions/reference/checking-claims.md).
- **Concord:** Close prose work with checked claims, assumptions, evidence types, and open triggers in [Closing work](../modules/concord/instructions/closing-work.md).
- **Compass:** Use [Architectural and stage audits](../modules/compass/instructions/audits.md) for broader structural reviews.
- **Mixed repositories:** Record what prose and code each own and when edits on one side trigger checking the other.

## Harness adapters (optional)

`AGENTS.md` and `docs/engineering/` stay the single authoritative source of project instructions. When the project uses an agent harness that supports path-scoped rules or lifecycle hooks, an adoption may propose thin zero-duplication adapters as setup awaiting the owner’s approval. Where the harness supports lifecycle hooks, always propose the compaction reminder: in-use reviews in several projects found task files not reopened after compaction although the main file says to (INVARIANT-RELOAD). Where feedback is at the regular level, also propose a merge reminder: after a merge command, it prints the pull requests merged since the last in-use review, counted as [In-use review](../modules/invariant/instructions/reference/in-use-review.md) says, and says when a review is due. In one project, a due review started seven merges late because only the agent’s attention kept the count. A hook in the project’s tracked settings may reach only sessions started in a checkout that holds it, and not delegates, so delegates get the compaction line in their brief ([delegating](../modules/concord/instructions/reference/delegating.md)).

- **Path-scoped pointers** (for example `.claude/rules/`, `.cursor/rules/`, or `.github/instructions/`) holding only a two-line pointer to open `docs/engineering/ui.md` for UI files, `docs/engineering/testing.md` for tests, or `docs/engineering/configuration.md` for config files. Never duplicate rules inside adapter files.
- **Lifecycle and tool reminders** (such as harness hooks or local Git hooks) reminding the agent to open `version-control.md` / `closing-work.md` before commits or pull requests, re-read open task files after context compaction, count the merges since the last in-use review after a merge, or block process-name kills (`pkill` / `taskkill /IM`).

## Layout

```text
AGENTS.md               primary rules, compiled owner settings, and task pointers
docs/engineering/       secondary: one short file per kind of task
  reference/            tertiary: rarely needed (child references linked from secondary files)
docs/adoption/          the adoption record, history for people
  status.md             what is still open, read during ordinary work
  praxevant.json        optional: the revision of each pillar, for the update tool
docs/decisions/         topical decision files updated in place (domain decisions may sit near their code)
docs/archive/           structured historical archive (never searched for active instructions)
```

1. Start `AGENTS.md` from [the project template](templates/project-instructions.md), keeping the Core Kernel, compiled owner settings from [`owner-settings.md`](owner-settings.md), and the primary bullets of the selected pillar(s).
2. Work through each selected pillar’s adoption guide, copying chosen files under `docs/engineering/` with exact names.
3. Remove `AGENTS.md` rows for omitted standalone files (recording waiting/excluded triggers in the adoption record), and omit inapplicable clauses in copied files (`waiting` on concrete future events).
4. Keep `AGENTS.md` as the primary entry point; add tool-specific wrapper files (e.g. `CLAUDE.md` or `.github/copilot-instructions.md`) only when a tool genuinely ignores `AGENTS.md`, pointing strictly to `AGENTS.md` without duplicating rules.

### Agent OS Kernel

| Pillar | Adoption folder |
| --- | --- |
| Concord | [Adaptive Engineering Collaboration](../modules/concord/adopt/README.md) |
| Compass | [Structured Development Planning](../modules/compass/adopt/README.md) |
| Invariant | [Specification Integrity Architecture](../modules/invariant/adopt/README.md) |

### Engineering Pillars

| Pillar | Adoption folder |
| --- | --- |
| Anvil | [Verified Construction Architecture](../modules/anvil/adopt/README.md) |
| Prism | [Type-Safe UI Architecture](../modules/prism/adopt/README.md) |
| Keystone | [Micro-Engine Architecture](../modules/keystone/adopt/README.md) |
| Folio | [Engineering Knowledge Architecture](../modules/folio/adopt/README.md) |
| Foundation | [Engineering Infrastructure](../modules/foundation/adopt/README.md) |

## Alignment

After adoption the pillars are in effect, while parts of the project may not meet them yet: the project is *in alignment* ([CORE-ALIGNMENT](../specification.md#adopting-implementing-and-alignment)). Implementing Praxevant is the work that ends it, for every pillar alike, documents included.

- **The alignment item.** Keep one item in `status.md` while the project is in alignment. Where the pillars’ *Check the project* steps did not run, it says the project is to be evaluated for alignment; once they ran, it is the alignment task, listing what is unaligned pillar by pillar, kept as planned work in the repository where the project plans there, and in a tracker only where the *Issues and tasks* setting allows creating items. Remove it once the project is aligned; an update that brings new rules adds it back.
- **The owner steers.** The owner decides which parts and pillars to align and in what order. When alignment cannot be finished and verified in one agent run, offer a staged plan whose first stage is the planning itself.
- **Normal work aligns what it touches**, within the task, and adds the rest to the alignment item instead of widening the change. It never cascades.
- **Documents too.** Reorganizing existing documents into Praxevant’s layout (`AGENTS.md` near the template’s rank, task-scoped instructions under `docs/engineering/`, live items in `status.md`, topical decision files updated in place, a structured archive excluded from active searches) is alignment: move misplaced material when the step is bounded, plan it first when the divergence is structural (a custom instruction compiler, a numbered decision log, broad root-document sprawl), and look for hashes, signatures or pins over files before moving them.
- **Leaving something out is an informed choice.** The owner may exclude a part, a rule or a whole pillar, recorded with its rule, reason and revisit trigger. Never propose an exclusion as the easy default to an owner who cannot judge what it gives up, and never leave a pillar out because the project lacks what it would build, such as a frontend.

## Checklist

Copy this list into the adoption record alongside each selected pillar’s general checklist and own steps:

- [ ] Repository topology chosen and recorded.
- [ ] Context, owner, and authority discovered.
- [ ] Only the essential questions asked, once, after a brief survey: feedback unless the owner's own defaults answer it, a blocking conflict if any, and adopt or implement where the request asks to implement; regular in-use evaluation recorded as started when chosen.
- [ ] The remote and target branch that the *Delivery* setting pushes to recorded, or local-only delivery until there is a remote and write access.
- [ ] Every owner setting installed, whichever pillars were adopted, and every pillar decision, each at its table's default unless the owner chose, marked *inferred*, and listed at the end of the final report and in the adoption record with its alternatives and how to change it.
- [ ] Every pillar decided with reason, trade-offs, and concrete revisit triggers.
- [ ] Prerequisites, exclusions, and Opinionated default groups resolved cleanly.
- [ ] `AGENTS.md` started from template cleanly (Core Kernel, compiled owner settings, selected pillar primary bullets); primary rules compared clause-by-clause with existing rules and kept near the top ahead of project sections; file length verified against template.
- [ ] Only the installed files, the records, and local rules and decisions the adoption itself replaces or answers changed, unless the owner asked to implement; the [alignment item](#alignment) is in `status.md`: the evaluation still due, or the alignment task with what is unaligned; and the final report says in plain words, pillar by pillar, what was adopted and what alignment would involve, and opens its [list of settings](owner-settings.md) with the three zones.
- [ ] Each selected pillar’s general and pillar-specific checklists completed one pillar at a time.
- [ ] Conflicts recorded with a recommendation, each rule the owner stated in force until they decide; boundary case and conflict exercised.
- [ ] Fresh-agent clean session tested on an invented multi-row task (including auto-loading check and transcript read listing), or single-session fallback limits and command recorded.
- [ ] Compiled owner settings restated at exact scope; the three decision zones match the installed rules, with the *never* list whole (`CONCORD-BOUNDS`); every exception in force beyond one task is in `status.md` as `CONCORD-EXCEPTION` says; adoption stayed within fan-out limit.
- [ ] Superseded/answered project docs updated in place or moved to the structured archive with links repaired cleanly.
- [ ] All checklists re-verified against evidence, then independently double-checked via fresh falsification review (or second pass if fan-out is `none` or the worker/harness cannot spawn one), with review saved and open items routed.
- [ ] Light adoptions (if requested) clearly recorded, with omitted files and rules marked *excluded* until a full adoption and omitted Foundational rules as conformance gaps.
- [ ] `status.md` contains only live open items linked from `AGENTS.md`.
- [ ] Where Python and a Praxevant clone are at hand, the manifest for [later updates](#updating-an-existing-adoption) written with `update_installed.py init`.
- [ ] The adoption committed as the installed *Delivery* setting says.
- [ ] Updated instructions re-read from disk before continuing, with delegates briefed to do the same.

See the [worked bootstrap](example.md) for a concrete example.

Standalone **Engineering Pillar** adoptions (without Concord or Compass) still take the Core Kernel (revision/status/feedback, the whole [baseline](../specification.md#baseline-and-essential-questions) with every owner setting, and that pillar’s primary bullets and prerequisites), plus a clear route for architectural findings (Concord’s `decisions.md` / `closing-work.md` or Compass’s `audits.md`).

Use [Invariant conformance](../modules/invariant/README.md#conformance) to evaluate declarations.
