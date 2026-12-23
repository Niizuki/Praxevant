# Adoption workflow and structural alignment

**Date** 2026-12-11 · **Updated** 2026-12-22 · **Status** Accepted

## A bare adoption request installs instructions only

*Recorded 2026-12-11; made general on 2026-12-20 by [adopting, implementing and alignment](#adopting-implementing-and-alignment).*

“Adopt Praxevant”, with nothing more, authorizes instructions and records. Setup that changes code, CI or configuration is proposed with the rule it serves and stays unmet until the owner approves it. Ten of eleven sessions in the [unprompted adoption trial](../audits/unprompted-adoption.md) already worked this way. The eleventh added a scheduled CI build that its rule asked for at the time. The owner chose the narrower reading because it keeps a one-line request predictable.

## Adopting, implementing and alignment

*Recorded 2026-12-20 (#353).*

Agents read "adopting Prism requires a user interface" as a precondition and left Prism out of projects without a frontend. The owner first chose that adoption builds all setup by default after a summary, then replaced that the same day: adoption only adopts, and later runs do the work. [CORE-ALIGNMENT](../../specification.md#adopting-implementing-and-alignment) defines the terms. *Adopting* writes the instructions and prepares the pillars as directives, and changes nothing else; the pillars are then in effect for all normal work. *Implementing* is the work that aligns the project with them, and a project is *in alignment* while parts of it do not yet meet them. One alignment item in the status file says the project is to be evaluated, or, once the pillars' project checks have run, is the alignment task, and it is removed once the project is aligned. The owner chooses what to align and in what order, with a staged plan when it does not fit one run. Normal work aligns what it touches, within the task, without cascading, which the owner said is expected and desired. A request to implement Praxevant is presumed to mean adopt, and the agent asks, among the essential questions, whether to start implementing too.

Alignment is one rule with no pillar exceptions: reorganizing existing documents, which adoption used to do under *Aligning existing structure*, is alignment too. Prism applies to every project, establishing a frontend library and small development frontends over command-line and service entry points, and excluding a pillar is an informed choice for an owner who knows what it gives up, never offered as the easy default. Before deciding, the owner weighed that a full adoption's *Check the project* steps already evaluate the project, so no second evaluation runs; that "larger projects" is judged by whether alignment fits one agent run, not by a number; and that "alignment" no longer names document reorganization alone.

## Updates are made by a tool and judged by an agent

*Recorded 2026-12-21.*

The owner asked for updating to be a first-class part of Praxevant. Until now an agent compared the whole installed text with the whole upstream change by eye, in every project and for every release. The [update tool](../../modules/invariant/tools/update_installed.py) now applies each change that fits cleanly and lists the rest, so an agent judges only what needs judgment, and a project can update some pillars and leave others at their revision. A small manifest names those revisions. This is the tooling that earlier decisions left until real adoptions showed the need, and eight have. Both stay optional: the adoption record is the authority, and an update can still be made by hand.

The tool prefers leaving something to the agent over guessing. It never touches text only the project has, never restores a rule the project removed, and does not install new files or settings, because those are decisions.

## Rules that every pillar shares are stated once

*Recorded 2026-12-21 (#353).*

The owner asked for every pillar to be scanned for exceptions and for mechanisms that should be general. A read-only audit of all eight at `5c5abbb` found fifteen. Eleven only contradicted rules already made, and follow them now: every pillar's light adoption records what it leaves out as *excluded*, not *waiting*; the general checklist, not each table, says which status a file left out gets; adoption steps that changed configuration or proposed CI checks for approval record them in the alignment item; Folio's own version of tidying what a change touches gives way to *Align what you touch*; the in-use review checkpoints and whether feedback is shown first are installed at their defaults instead of asked; and open questions live in the status file only.

The owner decided the other four the same day, each as recommended:

- **Whether a review may fix what it finds** is the eleventh owner setting, *Reviews* (CONCORD-REVIEW-FIX), *report only* by default. It was a question of Anvil's, although it binds every adoption.
- **What makes an automated check trustworthy** is one rule, ANVIL-CHECKS, for checks any pillar asks for. Folio, Prism, Foundation and Keystone had asked for different parts of it.
- **Anvil and Prism have no version of their own.** The Praxevant revision names the text of all eight pillars, and one list of statuses serves them, as one licence does. Their separate versions came from the time they were developed elsewhere. The owner asked later about a version for each pillar and decided for one version with a *Last changed* release for each in the [README](../../README.md#whats-inside): the pillars are tested together, and the label still shows whether a release touches a pillar. Every pillar starts at 0.2.4, whatever its last change was (the owner, 2026-12-22).
- **Anvil's add-ons hold only what no other rule asks for,** each with an ID. Three of the seven blocks repeated rules of other pillars, one with a different value.

Some differences stay because their subject needs them: KEYSTONE-TYPES converts one whole identity space at a time, because a half-converted one is unsafe; FOUNDATION-PREMIUM needs approval even under delegation; and user preferences are repaired rather than refused.

## Adoption asks its questions in one early batch

*Recorded 2026-12-12; since 2026-12-20 the batch holds only the essential questions, as [settings are installed at their defaults](owner-settings-and-authority.md#settings-are-installed-at-their-defaults-not-asked).*

An adoption asked the fan-out question before starting, the other settings with the feedback question, and the rest wherever a pillar checklist or a finding raised them, so the owner was asked several times. The owner asked for the questions to be front-loaded without weakening the rest of the adoption. The agent warns the owner at the start, surveys the project briefly to find which questions apply and what to recommend, and asks them in one numbered batch with defaults. That batch is the only point at which the adoption may wait, because the owner is usually present at the start and asking ends a turn in most tools. Where the tool lets the agent work on, it continues under the defaults. Questions that only the full work uncovers are collected and asked together at the end. One is asked earlier only when waiting for it would stop most of the remaining work. [Questions for the owner](../../adoption/README.md#questions-for-the-owner) holds the steps. Each pillar keeps its own questions in its adoption folder, and the steps link every pillar's list, so the questions stay with the pillar that owns them and are visible wherever that pillar is adopted.

## Adoptions are double-checked, and a light adoption can be asked for

*Recorded 2026-12-13.*

In the rounds of 2026-12-12 and 2026-12-13, a fresh reviewer found defects in every change its author had already checked, and an adopter's fresh review found two obligations marked as replaced that no installed rule carried (#196). The owner chose that an adopting agent double-checks every adoption and update before reporting it done, unless it was really small and the agent is certain of it. A reviewer who has not seen the work does it, within the fan-out setting, or the agent makes a second pass where the fan-out is none. The owner also asked for an optional light adoption of each pillar. It installs only the pillar's core files, named in its adoption folder, and skips the full specification read and the project checks. It still asks the owner's questions and compares the installed rules with the project's. The rules left out are recorded as excluded by the owner, scoped to the light adoption, so a Foundational one is a conformance gap until a full adoption. A bare request stays a full adoption, because the trials showed that a thorough adoption finds what a quick one misses.

## Adoption updates, migration deltas, and comparison modes

*Recorded 2026-12-14.*

Applying the `0.2.0+` remix and rework-depth updates to an adopting Godot game in an isolated session surfaced five recurring update frictions: existing projects lacked an explicit update sequence separate from initial adoption; discovering what behavior changed per instruction file required reading Git diffs manually; [`compare_installed.py`](../../modules/invariant/tools/compare_installed.py) reported noisy false positives on straight apostrophes/quotes, UK/US spelling variants, multi-paragraph local adaptations, and paraphrased instructions that preserved rule IDs; [`docs/id-migration.md`](../id-migration.md) mixed `instruction` rules with `spec-only` and `retired` IDs; and `CONCORD-STEWARD` lacked an explicit compiled form for task-scoped splits or separate-PR extraction under uniform deep rework.

The repository now records a dedicated update workflow and checklist in [`adoption/README.md`](../../adoption/README.md#updating-an-existing-adoption), per-file normative deltas and a `Scope` column (`instruction`, `spec-only`, `retired`) in [`docs/id-migration.md`](../id-migration.md#normative-deltas-by-instruction-file) backed by [`specification.md`](../../specification.md#evolution), scoped-split and separate-PR templates in [`adoption/owner-settings.md`](../../adoption/owner-settings.md#7-rework-depth--concord-steward), and default punctuation normalization alongside `--normalize-spelling`, `--id-coverage`, and `<relpath>:<TEXT>` / `*:<TEXT>` scoped deviations in `compare_installed.py` (while keeping single-paragraph safety for bare entries).

## Structural alignment during adoption and remaining update edges

*Updated 2026-12-14.*

Applying Praxevant `0.2.0+` in an adopting database specification via a fresh session confirmed that the dedicated update guide, `Scope` column, `--id-coverage`, typographic normalization, and scoped `--deviations` resolved earlier friction cleanly while exposing six remaining edges plus a broader question on legacy repository layouts:

1. **Structural alignment with explicit rework planning, since replaced by `CORE-ALIGNMENT`, above ([`Aligning existing structure`](../../adoption/README.md#alignment)):** Adoptions and updates align project files to Praxevant’s paradigm (`AGENTS.md`, `docs/engineering/`, `docs/adoption/`, domain-proximate topical documents and unnumbered decision files, and a structured archive). Where full reorganization is disproportionate during an initial instructions-only pass (such as a deeply divergent layout, custom instruction compiler, monolithic or numbered decision log, or root document sprawl), agents install instructions and records safely without breaking existing guards, write an explicit realignment plan, and queue it as a high-priority follow-up for a dedicated rework run unless the owner grants an explicit exception.
2. **Remaining update edges:** Repaired broken historical links (`reference/audits.md` → `audits.md`), copied helper scripts (`list_instruction_reads.py`), `collaboration.md` IDs (`CONCORD-INVOLVEMENT`, `CONCORD-CONSULTATION-STYLE`), `docs/` code-span collisions, worker/harness limits when spawning a fresh reviewer is unavailable, `(inferred <date>, awaiting owner confirmation)` formatting (the second half was retired in 0.2.2) in [`adoption/owner-settings.md`](../../adoption/owner-settings.md), `changing remotes` / `destructive or externally consequential checks` in [`project-instructions.md`](../../adoption/templates/project-instructions.md), placeholder wrapping of the single-/partial-pillar author note, and `--ignore-placeholders` in [`compare_installed.py`](../../modules/invariant/tools/compare_installed.py) so conforming installs can exit `0`.

## One skill for installing and updating, none for the pillars

*Recorded 2026-12-22.*

The owner asked whether the pillars should become skills, to make agents' work easier without overcomplicating it. They do not. A skill loads when a task matches its description, while a pillar is a topic, so one bug fix would need several; the primary rules must hold when no skill loads; and skills with the same content would be second copies that drift. The main file's task table already sends an agent to the right guide. The owner chose one optional [skill](../../skills/praxevant/SKILL.md) for the moment before a project has Praxevant, and for updates. It holds no rules and no steps of its own, only where to get the source and which part of the [adoption guide](../../adoption/README.md) to follow. An adoption never installs it, because it belongs to a person and not to a project. Skills that only point to each task guide stay an option if agents again fail to open them; the [in-use evaluations](../../modules/invariant/feedback.md#in-use-evaluation) would show it.
