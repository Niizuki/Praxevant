# Adopt Praxevant

Give an agent Praxevant, a target repository, and the scope to adopt. Treat adoption as a setup session: compile the selected pillars into durable, version-controlled instructions (`AGENTS.md` and task-scoped files) so future sessions work from the target checkout alone, independent of chat history, agent memory, or access to Praxevant.

> Adopt Praxevant in this project. Install the selected pillars in the project's existing agent instructions and verify that a fresh agent can find and use them.

An explicit adoption request starts immediately within granted scope; an unqualified request covers every applicable pillar and authorizes instructions and records only. Ask the owner’s questions together early in one batch — the **only** point at which adoption waits for the owner. Never stop to ask which pillars to adopt or how to settle a conflict: record questions with a recommendation, adopt unaffected parts, and leave affected claims open (`CORE-AUTHORITY`). Propose setup changes to code, CI, or config alongside the rule they serve, marked unmet until approved. Requests to evaluate or audit authorize examination only; [updates](#updating-an-existing-adoption) compare recorded pins against new sources before editing. Always double-check before finishing unless the change is tiny and certain.

## Pace

Adoption is slow, deliberate setup — never compress or skip steps to save tokens or turns, and let only the owner narrow scope (such as [light adoption](#light-adoption)). Trials consistently showed that reading each specification in full finds issues that skimming installed files misses.

- Work **one pillar at a time**, completing both its general checklist and its own checklist before opening the next pillar. When adopting from both sets, work through selected [**Agent OS Kernel**](../specification.md#two-sets) pillars first (`Concord` → `Compass` → `Invariant`) before **Engineering Pillars**, so authority, standing settings, and review/closure rules are active before technical sweeps.
- Work sequentially as one agent and obey `CONCORD-FANOUT` (one subagent at a time by default — unbounded parallel bursts burn quotas without finding more).
- Read each full specification (or light-adoption core files) plus relevant target code, configs, and history before writing.
- Tick an item only with direct observed evidence (command output, file and line); unticked evidence means unknown. Mark impossible or prohibitively costly items *unexercised* with the reason.
- Perform a final verification pass across every checklist before closing.

## Questions for the owner

Survey just enough first to know which questions apply, then ask them **once in one numbered batch** (most consequential first, each with a clear recommendation and a without-answer default worded with who acts — e.g. *"I install it"* or *"you install it yourself"*):

1. **Warn up front** (1–2 sentences) that adoption takes a while and you will ask a short batch of questions after a quick survey.
2. **Survey briefly** while single-agent: existing rules/owner preferences, repo topology, remotes, whether the host auto-deletes merged branches, CI setup, paid services, UI presence/style, external trackers, and outside-project build/check needs.
3. **Ask the batch together:**
   - **Standing owner settings ([`owner-settings.md`](owner-settings.md)) `[CORE-SETTINGS]`:** Ask all eight for **full Praxevant**, the **Agent OS Kernel**, or Concord (or only those relevant to standalone **Engineering Pillars**, or **Compass**/**Invariant** without **Concord**, unless the owner opts into the Agent OS Kernel): *autonomy*, *fan-out*, *delivery*, *merging* (with merged branch deletion unless host auto-deletes), *outside-project changes*, *defects outside the task*, *rework depth*, and *candor*. Note where tools guard actions like opening PRs or deleting branches, and offer to enable host auto-deletion if off.
   - **Feedback to Praxevant `[CORE-FEEDBACK]`:** Ask Invariant’s universal feedback question in every adoption (whichever pillars are selected).
   - **Planning expansions `[CORE-EXPANSIONS]`:** Ask Compass’s universal planning-expansion question in every adoption (*strict* default: commissioned scope only; *natural*: 1 natural expansion when planning substantial work; or *exploratory*: 2 natural expansions + 1 speculative bet when planning, plus 1+ grounded natural proposals at meaningful feature/stage completion), recording the chosen rung in `planning.md` (or the main file’s owner section when Compass is not adopted).
   - **Exclusions & visible conflicts `[CORE-AUTHORITY]`:** Named rules/pillars to omit and early rule conflicts.
   - **Outside check requirements `[CONCORD-OUTSIDE]`:** Placed after the outside-changes setting — e.g. browsers or tools checks need and why.
   - **Per-pillar questions:** Only those from the table below that apply.
4. **Proceed cleanly:** Continue on unaffected work under defaults (*inferred*) if your harness runs asynchronously; otherwise wait once for answers, restate each returned answer at exact recorded scope (`CONCORD-BOUNDS`), and apply.
5. **Queue later questions** (new conflicts, CI edits, outside installs) into `status.md` and present them with the final report unless one blocks nearly everything. (Headless runs place unanswered questions at the top of the final report.)

| Set | Pillar | Its questions |
| --- | --- | --- |
| Kernel | Concord | [Familiarity, involvement, limits, and the eight standing settings](../modules/concord/adopt/README.md#questions-for-the-owner) |
| Kernel | Compass | [Planning expansion rung and what agents may change in a tracker](../modules/compass/adopt/README.md#questions-for-the-owner) |
| Kernel | Invariant | [Universal feedback question and in-use evaluation checkpoints](../modules/invariant/adopt/README.md#questions-for-the-owner) |
| Engineering | Anvil | [Whether a review may fix what it finds](../modules/anvil/adopt/README.md#questions-for-the-owner) |
| Engineering | Prism | [The look the owner wants](../modules/prism/adopt/README.md#questions-for-the-owner) |
| Engineering | Keystone | [None of its own](../modules/keystone/adopt/README.md#questions-for-the-owner) |
| Engineering | Folio | [None of its own](../modules/folio/adopt/README.md#questions-for-the-owner) |
| Engineering | Foundation | [Where checks run, and approval of paid products in use](../modules/foundation/adopt/README.md#questions-for-the-owner) |

## Light adoption

Only when the owner explicitly asks for it (a bare request stays a full adoption):

- **Always run:** Template primary setup, the owner question batch, rule-by-rule comparison against existing instructions, `status.md`, and the closing double-check.
- **Install only core files:** For each light pillar, read its `adopt/` guide and install only the files listed under *Light adoption*, skipping full spec reads and *Check the project* sweeps.
- **Record exclusions honestly:** Mark omitted rules *excluded* (`"light adoption, until a full adoption is asked for"`) and flag any omitted Foundational rule as a conformance gap with its trigger in `status.md`. State verified scope accurately.

| Set | Pillar | Its core |
| --- | --- | --- |
| Kernel | Concord | [Decisions, Closing work, and Git and publishing](../modules/concord/adopt/README.md#light-adoption) |
| Kernel | Compass | [Planning](../modules/compass/adopt/README.md#light-adoption) |
| Kernel | Invariant | [Writing rules and feedback on rules](../modules/invariant/adopt/README.md#light-adoption) |
| Engineering | Anvil | [Testing](../modules/anvil/adopt/README.md#light-adoption) |
| Engineering | Prism | [User interface, where screens exist](../modules/prism/adopt/README.md#light-adoption) |
| Engineering | Keystone | [Code boundaries](../modules/keystone/adopt/README.md#light-adoption) |
| Engineering | Folio | [Documentation, without CI check proposals](../modules/folio/adopt/README.md#light-adoption) |
| Engineering | Foundation | [Reliable code](../modules/foundation/adopt/README.md#light-adoption) |

## Procedure

1. **Decide topology first.** Inspect layout, ownership, releasability, visibility, and CI; pick and record existing layout, modular monorepo, or coordinated repos.
2. **Discover context and ask the question batch.** Read code, configs, local rules, preservation obligations, verification paths, and owner preferences. Run the single-batch survey and ask [Questions for the owner](#questions-for-the-owner) (`CORE-SETTINGS`, `CORE-FEEDBACK`, `CORE-EXPANSIONS`, pillar questions). Record defaults as *inferred* until confirmed; send zero feedback before approval. `[CORE-INTENT, CORE-TRACE, CORE-SETTINGS, CORE-FEEDBACK, CORE-EXPANSIONS]`
3. **Resolve profile and compare existing rules.** Work through every pillar ([Deciding each pillar](#deciding-each-pillar)), resolving prerequisites, active rules vs candidates, inapplicable scopes, and Opinionated default groups. Compare every installed rule clause-by-clause against local rules, preserving stricter local rules and escalating genuine conflicts (`CORE-AUTHORITY`) rather than silently choosing one.
4. **Install persistent instructions.** Build `AGENTS.md` from [the project template](templates/project-instructions.md):
   - Keep the Core Kernel, applicable settings compiled to verbatim single lines from [`owner-settings.md`](owner-settings.md), and the primary bullets of the selected pillar(s).
   - Work through each selected pillar’s `adopt/` decision table, `general-checklist.md`, and `checklist.md`. Keep exact Praxevant wording and rule IDs unless the owner grants a local clearer wording that loses no obligation (record ID + reason as a deviation); where a local rule duplicates clauses, keep one statement after checking clause parity. Updates diff upstream files between recorded commit pins and apply deltas.
   - Keep `AGENTS.md` near its rank (`INVARIANT-INS-AUDIENCE`): place primary rules and task tables ahead of existing project sections, move reference detail into `reference/` files (`2-hop routing` via secondary files), match the template’s length, and prune unused waits-for-the-owner items. Follow [Aligning existing structure](#aligning-existing-structure) when an existing repository’s layout or decision logs differ substantially.
   - Update superseded or answered local decisions in place (or move retired snapshots to the structured archive with a link to their successor), fix stale docs, and populate the [adoption record](templates/adoption-record.md) plus live [`status.md`](templates/adoption-record.md#status-file) with rule [statuses](templates/adoption-record.md#statuses) and exact commit pin (`CORE-REVISION`).
5. **Carry out authorized setup.** If instructions-only, record setup requiring code/CI/config edits as unmet; propose optional [harness adapters](#harness-adapters-optional) awaiting owner approval. Where Foundation code/infra work is authorized, write [technology decision records](../modules/foundation/templates/technology-decision.md) and apply [timing, slice, and preservation rules](../modules/foundation/technology-selection.md#timing-and-scaffolding) (`CORE-FAILURE`, `CORE-ENFORCE`, `CORE-EARLY-DISCIPLINE`, `CORE-STEWARDSHIP`, `CORE-PROPORTIONATE-FORMALISM`).
6. **Exercise behavior and test clean loading.** Run each pillar’s *Check the project* steps (or light-core steps) honoring `CONCORD-OUTSIDE` and keeping scratch work in the system temp folder. Verify representative cases including a conflict and boundary case. When possible, start a **new fresh session** (not a subagent, per [`INVARIANT-INS-VERIFY`](../modules/invariant/instructions.md#behavioral-verification)) in the adopted checkout on an invented multi-row task (covering commits/merges/delegation): test auto-loading with tools disabled (or ask about a rule first before any tool call), and read its tool calls from transcripts to confirm it opens secondary files as work reaches new rows. If no new session can start, walk through yourself, record both limits as unknown, and give the owner the launch command.
7. **Close, double-check, and start evaluation.** Re-verify every checklist tick against its evidence, then run an independent falsification check unless the update is trivial and certain:
   - Within `CONCORD-FANOUT`, brief a fresh reviewer (or self-check from disk and disclose the limit when fan-out is `none` or the worker/harness cannot spawn a fresh reviewer) to falsify: all selected rules installed verbatim or statused, owner answers recorded at stated scope, waits-for-owner matches installed files, zero dead file pointers, and every tick backed by evidence.
   - Save the dated, scoped review, route unresolved work cleanly, run [`compare_installed.py`](../modules/invariant/tools/compare_installed.py) (with `--deviations`, plus `--ignore-placeholders`, `--normalize-spelling`, or `--id-coverage` as needed; note `--ignore-placeholders` still verifies surrounding static text around placeholders, `--deviations` ignores `#` comment lines, and Decision Table replacements/omissions such as `PRISM-DEV-UI` or omitted `reference/tracker.md` pointers and stricter local rules belong in `--deviations` with `#` rationale comments rather than placeholder suppression, and each instruction file of the project’s own is listed there as `<relpath>:own file`) to verify zero unrecorded drift, and record the start of regular [`in-use evaluation`](../modules/invariant/feedback.md#in-use-evaluation) when chosen.
8. **Reload from disk.** Before continuing in the same session, re-read the updated `AGENTS.md` and next task files from disk, and instruct any subagents you launch afterward to read the target checkout’s `AGENTS.md` from disk (`INVARIANT-TRANSMISSION`).

## Updating an existing adoption

When updating a project that already pins an earlier Praxevant commit, inspect what changed upstream before editing installed instructions:

1. **Read the upstream delta first.** Review the [changelog](../CHANGELOG.md), the per-file [normative deltas](../docs/id-migration.md#normative-deltas-by-instruction-file), and a pin-to-target diff from [`compare_installed.py`](../modules/invariant/tools/compare_installed.py) (its `--praxevant` needs a Git clone of Praxevant holding both the pin and the target, not a snapshot without history; `--to <target>`, adding `--normalize-spelling` when matching UK/US variants and `--id-coverage` to see missing rule IDs without prose noise). Note any pre-release (`Unreleased`) changes if pinning a commit ahead of a tagged release.
2. **Preserve settled project state.** Keep owner rulings, each setting line's existing `chosen` or `inferred` marker in the form it was written (an update does not rewrite an older marker into the current form, and a recompiled line keeps its marker), active exclusions, stricter local rules, recorded deviations (which may use `<relpath>:<TEXT>` or `*:<TEXT>` plus blank/`#` comment lines in a scoped `--deviations` file to document intentional Decision Table replacements/omissions and stricter local clauses), and frozen historical adoption records untouched — repairing or annotating only links inside historical tables that would otherwise break when upstream moves files (such as `reference/audits.md` → `audits.md`) so link checks stay green; append a new dated update section in the adoption record and supersede the prior pin decision only in part.
3. **Apply Kernel-first file moves and renames.** Work in Kernel-first order (**Concord** → **Compass** → **Invariant**, then selected **Engineering Pillars**). Where upstream moved or reassigned task files (such as `reference/audits.md` promoted to `audits.md`, `closing-work.md` moved to Concord, or `reference/agent-tools.md` moved to Keystone), update relative links, backticked prose paths, solution/documentation index entries, `AGENTS.md` task-table rows, and `2-hop` secondary-to-tertiary pointers together. Sync copied Praxevant helper scripts in the adoption folder (such as `list_instruction_reads.py`) when upstream changes them. When citing Praxevant files inside another repository’s records, link upstream URLs or omit a colliding repository prefix so automated path guards (`FOLIO-CHECK`) do not flag missing local paths.
4. **Migrate rule IDs, settings, and alignment.** Replace retired or pre-brand rule IDs in installed instructions, `collaboration.md`, and `status.md` using the [identifier migration map](../docs/id-migration.md), consulting its `Scope` column so `spec-only` rules are not forced into installed task files (note `CONCORD-INVOLVEMENT` and `CONCORD-CONSULTATION-STYLE` still migrate inside `collaboration.md`). Add newly introduced standing settings compiled verbatim from [`owner-settings.md`](owner-settings.md) (marked *inferred* until confirmed by the owner), remove answered or superseded items cleanly, and follow [Aligning existing structure](#aligning-existing-structure) to keep `AGENTS.md` concise or plan dedicated structural rework where needed.
5. **Verify, compare, reload, and double-check.** Re-run project build, link, and instruction-sync checks, confirm clean rule coverage and deliberate deviations with [`compare_installed.py`](../modules/invariant/tools/compare_installed.py) (`--id-coverage`, `--ignore-placeholders`, `--normalize-spelling`, and commented/scoped `--deviations`; remember `--ignore-placeholders` catches missing or altered static text around placeholders) against the new pin, find the project’s checks that recognize rule IDs by their shape, such as a prefix pattern, and prove that each still fails on an invented ID in the new style, reload `AGENTS.md` and changed files from disk (`INVARIANT-TRANSMISSION`), and run the [step 7](#procedure) independent falsification check (self-checking from disk and disclosing the limit when fan-out is `none` or the worker/harness cannot spawn a fresh reviewer).

### Update checklist

Copy this short checklist into the dated update section of the project’s adoption record:

- [ ] Reviewed `CHANGELOG.md`, per-file normative deltas, and `compare_installed.py --to <target>` (`--id-coverage`) from the prior pin before editing.
- [ ] Applied any upstream file moves and renames in Kernel-first order, or noted that upstream moved none; migrated active rule IDs (`instruction` scope plus `collaboration.md` / `status.md`), synced copied helper scripts (such as `list_instruction_reads.py`), and repaired moved-file links, historical broken targets, backticked prose paths, index/solution entries, and `2-hop` pointers.
- [ ] Preserved settled exclusions, stricter local rules, frozen history, and scoped deviations; superseded the prior pin decision in part; aligned layout or queued a dedicated structural-rework plan per [Aligning existing structure](#aligning-existing-structure).
- [ ] Added or updated compiled standing settings from [`owner-settings.md`](owner-settings.md) (new unconfirmed defaults marked *inferred* and queued cleanly) and re-statused superseded items in `status.md`.
- [ ] Proved that each project check recognizing rule IDs by shape fails on an invented new-style ID.
- [ ] Passed project build/doc/guard checks, verified zero unrecorded drift via `compare_installed.py` against the new pin, reloaded updated files from disk, and completed the step-7 independent falsification check (disclosing limits if self-checked without subagent capability).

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

`AGENTS.md` and `docs/engineering/` stay the single authoritative source of project instructions. When the project uses an agent harness that supports path-scoped rules or lifecycle hooks, an adoption may propose thin zero-duplication adapters as setup awaiting the owner’s approval. Where the harness supports lifecycle hooks, always propose the compaction reminder: in-use reviews in three projects found task files not reopened after compaction although the main file says to. Where feedback is at the regular level, also propose a merge reminder: after a merge command, it prints the pull requests merged since the last in-use review, counted as [rule feedback](../modules/invariant/instructions/reference/rule-feedback.md) says, and says when a review is due. In one project, a due review started seven merges late because only the agent’s attention kept the count.

- **Path-scoped pointers** (for example `.claude/rules/`, `.cursor/rules/`, or `.github/instructions/`) holding only a two-line pointer to open `docs/engineering/ui.md` for UI files, `docs/engineering/testing.md` for tests, or `docs/engineering/configuration.md` for config files. Never duplicate rules inside adapter files.
- **Lifecycle and tool reminders** (such as harness hooks or local Git hooks) reminding the agent to open `version-control.md` / `closing-work.md` before commits or pull requests, re-read open task files after context compaction, count the merges since the last in-use review after a merge, or block process-name kills (`pkill` / `taskkill /IM`).

## Layout

```text
AGENTS.md               primary rules, compiled owner settings, and task pointers
docs/engineering/       secondary: one short file per kind of task
  reference/            tertiary: rarely needed (child references linked from secondary files)
docs/adoption/          the adoption record, history for people
  status.md             what is still open, read during ordinary work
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

## Aligning existing structure

Adoption and updates align the project’s files to Praxevant’s paradigm (`AGENTS.md` near the template’s rank, task-scoped instructions under `docs/engineering/`, living open items in `status.md` separately from `docs/adoption/` history, domain-proximate topical documents and unnumbered topical decision files updated in place, and a structured archive under `docs/archive/` excluded from active instruction searches) instead of carrying divergent legacy layouts forward indefinitely:

- **Realign in place when bounded:** Move misplaced reference material out of `AGENTS.md` into `reference/` (`2-hop routing`), split misplaced historical records or checklists out of live instructions, and reconcile documentation or build indexes.
- **Plan first when divergence is structural:** When full reorganization is too large for an initial instructions pass (such as a pre-existing repository adopting Praxevant for the first time with a deeply divergent layout, a custom multi-file instruction compiler, a monolithic or numbered decision log, or broad root-document sprawl), adopt Praxevant as **instructions and records first** without breaking existing build or link guards. Write an explicit structural realignment plan (current vs target layout, migration steps, link and guard updates, and verification) and record it as a **high-priority follow-up** in `status.md` (and the planning index when Compass is adopted) for a **dedicated rework run**.
- **Look for pinned documents before planning a move:** search for hashes, signatures or pins over the files to be moved or renamed, such as a SHA-256 manifest or a protocol freeze, and plan their update with the owner.
- **Explicit owner exceptions only:** Retain a legacy layout permanently only when the owner explicitly rules an exception, recording the affected rule, rationale, and a concrete revisit trigger in the adoption record.

## Checklist

Copy this list into the adoption record alongside each selected pillar’s general checklist and own steps:

- [ ] Repository topology chosen and recorded.
- [ ] Context, owner, and authority discovered.
- [ ] Single-batch owner questions asked after a brief survey (with recommendations and defaults); later questions queued cleanly.
- [ ] Universal feedback and planning-expansions questions asked and recorded; regular in-use evaluation recorded as started when chosen.
- [ ] Every pillar decided with reason, trade-offs, and concrete revisit triggers.
- [ ] Prerequisites, exclusions, and Opinionated default groups resolved cleanly.
- [ ] `AGENTS.md` started from template cleanly (Core Kernel, compiled owner settings, selected pillar primary bullets); primary rules compared clause-by-clause with existing rules and kept near the top ahead of project sections; file length verified against template.
- [ ] Project structure aligned per [Aligning existing structure](#aligning-existing-structure), or explicit structural-realignment plan recorded as high-priority rework in `status.md`.
- [ ] Each selected pillar’s general and pillar-specific checklists completed one pillar at a time.
- [ ] Cross-pillar conflicts recorded with a recommendation; boundary case and conflict exercised.
- [ ] Fresh-agent clean session tested on an invented multi-row task (including auto-loading check and transcript read listing), or single-session fallback limits and command recorded.
- [ ] Compiled owner settings restated at exact scope; waits-for-the-owner matches installed rules; adoption stayed within fan-out limit.
- [ ] Superseded/answered project docs updated in place or moved to the structured archive with links repaired cleanly.
- [ ] All checklists re-verified against evidence, then independently double-checked via fresh falsification review (or second pass if fan-out is `none` or the worker/harness cannot spawn one), with review saved and open items routed.
- [ ] Light adoptions (if requested) clearly recorded with omitted files/steps marked waiting for full adoption.
- [ ] `status.md` contains only live open items linked from `AGENTS.md`.
- [ ] Updated instructions re-read from disk before continuing, with delegates briefed to do the same.

See the [worked bootstrap](example.md) for a concrete example.

Standalone **Engineering Pillar** adoptions (without Concord or Compass) still take the Core Kernel (`Stay within the task`, revision/status/feedback, relevant compiled owner settings, and that pillar’s primary bullets and prerequisites), plus a clear route for architectural findings (Concord’s `decisions.md` / `closing-work.md` or Compass’s `audits.md`).

Use [Invariant conformance](../modules/invariant/README.md#conformance) to evaluate declarations and preserve source-specific conformance rules for Anvil and Prism.
