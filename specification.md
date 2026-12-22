# Composition specification

Praxevant attempts a unified, composable Agent OS for software development across two sets: an [**Agent OS Kernel**](#two-sets) (**Concord**, **Compass**, **Invariant**) and [**Engineering Pillars**](#two-sets) (**Anvil**, **Prism**, **Keystone**, **Folio**, **Foundation**). Pillars are peers with independent adoption surfaces. Invariant governs specification integrity, not a pillar’s technical choices. Each requirement has one authoritative owner. Compose by applying requirements together and linking their owners. An example in one pillar cannot redefine another pillar’s rule.

## Two sets

Praxevant’s eight pillars divide explicitly into two complementary sets, and every pillar declares its set in its own `README.md` and `adopt/README.md`:

- **Agent OS Kernel** ([Concord](modules/concord/README.md), [Compass](modules/compass/README.md), [Invariant](modules/invariant/README.md)) governs **how agents operate** — authority, standing settings, Git delivery, task closure, fresh reviews, multi-stage planning, and instruction integrity. It is artifact- and stack-agnostic, applying equally to software, prose, operations, or research repositories without imposing technical architecture rules.
- **Engineering Pillars** ([Anvil](modules/anvil/README.md), [Prism](modules/prism/README.md), [Keystone](modules/keystone/README.md), [Folio](modules/folio/README.md), [Foundation](modules/foundation/README.md)) govern **what the engineered system and its artifacts must satisfy** — verification evidence, typed UI contracts, capability boundaries, repository knowledge, and operational, security, and configuration reliability. They defer agent authority, delivery, and planning mechanics to the Kernel (or to the project’s own workflow when adopted standalone).

Three practical consequences follow from the two-set split:

1. **Three standard adoption scopes** sit alongside per-pillar selection: adopt the **Agent OS Kernel** alone (or [Concord](modules/concord/README.md) alone for daily work), **selected Engineering Pillars**, or **full Praxevant**.
2. **Kernel-first adoption order:** when adopting from both sets, work through selected **Agent OS Kernel** pillars first ([Concord](modules/concord/README.md) → [Compass](modules/compass/README.md) → [Invariant](modules/invariant/README.md)) before **Engineering Pillars**, so owner settings, authority boundaries, and review/closure mechanics are active before exercising technical sweeps.
3. **Peer status preserved:** neither set outranks the other on domain technical choices, and every pillar remains independently adoptable.

## Engineering position

“We are software engineers, not software police. If you don’t like something, change it. But it works for us.” Praxevant welcomes selective adoption, suggested changes and forks. State which guarantees a local variation preserves.

Praxevant spends time and tokens to raise quality only where a mistake costs more than the check, and never drops a required check to save them. [CORE-PROPORTIONATE-FORMALISM](#opinionated) keeps ceremony in proportion.

Authors take concrete positions, explain benefits, costs and credible alternatives, and keep guidance actionable over the life of the system, including recovering intent for the next engineer or agent. Express guarantees independently of language, vendor and stack. Use idiomatic mechanisms that actually deliver the guarantee and disclose any shortfall. Invariant [reviews classification](modules/invariant/README.md#review-classification) and [pillar boundaries](modules/invariant/README.md#review-pillar-boundaries) when a position or its ownership changes.

## Adoption classes

| Class | Default |
| --- | --- |
| Foundational | Apply when relevant. An unmet requirement is an explicit conformance gap. |
| Opinionated | Include and disclose applicable defaults during adoption. Only the user can exclude or replace them. |
| Advocated | Actively assess applicability and propose adoption where beneficial. Selection requires a decision within granted authority. |
| Recommended | Consider during relevant work and suggest when useful. |
| Informative | Reference material. Select individual ideas only after independent investigation and justification. |

Classify a pillar, profile, section or individual rule at the narrowest meaningful scope. A selected extension can contain Foundational requirements. MUST, SHOULD and MAY express normative strength inside the selected scope. When uncertain whether a requirement is Foundational or Opinionated, presume Foundational until a reasoned alternative preserves its guarantees.

Give each Foundational requirement and each independently excludable preference a stable identifier so a project can name what it meets, misses or excludes. Retain identifiers across moves and renames. Resolve prior profiles by their recorded revision and meaning, mapping retired or split IDs to their successors. Never recycle an ID. Persist exclusions and replacements with their scope and dependent guarantees; exclusions never silently propagate or reset on update. Disclose new Opinionated defaults on update without reopening settled choices or turning disclosure into an approval gate.

## Foundational

- **CORE-INTENT** Preserve user intent as verifiable outcomes. Identify meaningful assumptions and unknowns, the evidence needed to resolve them and when to revisit them.
- **CORE-TRACE** Distinguish the requested outcome from a suggested implementation, a provisional assumption and an authorized decision. Record material rationale, ambiguities, consequences if an assumption proves false and the evidence that would resolve it. Trace important outcomes to acceptance evidence. Revisit affected contracts, verification and documentation when intent changes.
- **CORE-FAILURE** Evaluate failure, recovery, observability and security during design. Use [Foundation](modules/foundation/README.md) for the corresponding engineering contracts.
- **CORE-ENFORCE** Enforce meaningful boundaries through types, build or automated checks when feasible; [ANVIL-CHECKS](modules/anvil/specification/verification.md#checks-a-project-adds) says what makes any such check trustworthy. Verify behavioral changes through [Anvil](modules/anvil/README.md).
- **CORE-AUTHORITY** Preserve established authority. First check whether both rules can be satisfied. For a genuine conflict between pillars, local rules, user decisions or a revision and a previous adoption, identify both sources, the incompatibility, feasible options, recommended choice and conformance consequences. Ask the authorized decision-maker, continue independent authorized work, and keep the affected claim open. Until they decide, a rule the owner stated stays in force, never put on hold for the Praxevant rule or the recommendation, except that one stated later against the *never* list waits for their answer (CONCORD-BOUNDS); the instructions name the Praxevant rule beside it as open. Persist and verify the resolution. A decision to accept a gap still leaves a gap.
- **CORE-REVISION** The Praxevant revision names the text of every pillar; no pillar carries a version of its own. Track the umbrella and selected pillar revisions, applicability, deviations and evidence. Review evolution and compatibility intentionally. Update conformance evidence when relevant requirements or architecture change.

## Opinionated

- **CORE-EARLY-DISCIPLINE** Invest early in repeatable engineering discipline, especially where weak foundations multiply rework. Favor DRY and correctness by construction over narrowly interpreted YAGNI. A deliberate foundation, durable evidence or a clear seam justifies work that benefits later changes.
- **CORE-STEWARDSHIP** Apply engineering stewardship as work proceeds. Improve touched areas progressively, check whether earlier architectural investments still pay off and propose deeper changes within [Concord’s authority rules](modules/concord/README.md). DRY applies to knowledge, contracts and repeated workflows as well as code.
- **CORE-PROPORTIONATE-FORMALISM** Match ceremony to enduring benefit. Avoid speculative features, empty abstractions and fragmentation. Promote practices that give future contributors observable, reproducible feedback.

[Foundation](modules/foundation/technology-selection.md) owns conventional technology selection. [Folio](modules/folio/README.md#opinionated--organize-by-domain-and-proximity) owns the default language for internal engineering material.

## Instructional Economy

Keep the entry point brief enough to use and complete enough to surface every applicable obligation. Identify when to read each scoped instruction file and where its authority lives. Preserve strength, exceptions and escalation conditions during compression. Repeat a critical constraint at the point of action only when needed for reliable execution. Verify that a new contributor can discover operative rules, current work and unresolved obligations from the repository. See the [adoption procedure](adoption/README.md) and [Invariant](modules/invariant/README.md) for transmission and verification.

## Rule priority

Priority decides where a rule lives in a project’s instructions; adoption class separately decides how binding it is.

| Priority | Place in the project |
| --- | --- |
| Primary | The main instruction file |
| Secondary | A short file for one kind of task |
| Tertiary | A reference file for something rare |
| Setup | Applied during adoption and left out, or kept by a build or check |

Rank a rule by how often it applies and what missing it costs. A rare rule that prevents serious harm is primary. The main file holds the Core Kernel (project overview, commands, the baseline’s owner settings and primary rules, Praxevant status/feedback and task tables) plus the primary bullets owned by the selected pillar(s). It names every standalone task file and when to open it; a secondary file may own the pointer to a child reference file inside its own pillar so the root table stays small. Organize those files by task, each belonging to one pillar so a project can adopt any selection.

The [project template](adoption/templates/project-instructions.md) holds the primary rules. In this repository, every pillar follows a uniform directory layout (`README.md` with its SVG badge, subtitle, explicit set declaration from [Two sets](#two-sets) and `adopt/README.md` link; `adopt/` for setup files never copied to projects, including its set declaration in `adopt/README.md`; and `instructions/` for task files, with no duplicate `adoption/` folders or nested repo chrome), verified by `tools/check_spec.py`. Only the owner can remove an applicable primary rule from a project.

## Baseline and essential questions

**CORE-BASELINE** Two lists decide what an adoption does without the owner and what it asks. The **baseline** is what every adoption, full or light, installs without asking, whichever pillars it selects and even where the pillar that owns an item is not adopted: every owner setting (CORE-SETTINGS) and the three decision zones they work within (CONCORD-BOUNDS), because a setting is only safe inside limits it cannot loosen; the primary rules *Stay within the task*, *Write for the owner in plain words* and *Align what you touch* (CORE-ALIGNMENT); and Concord's delegating reference, `reference/delegating.md`, with its row in the main file, so that work with subagents stays efficient however few pillars are adopted. The final report lists the baseline with how to change or remove each item. The **essential questions** are the only things an adoption asks the owner: whether agents may send feedback to Praxevant (CORE-FEEDBACK), unless the owner's own defaults already say; a conflict that blocks most of the adoption, where one exists (CORE-AUTHORITY); and, where the request asks to implement Praxevant, whether to adopt only or also start implementing (CORE-ALIGNMENT). Everything else takes its default. Either list grows only by a change to this rule that names the list an item joins and why. An item joins the essential questions only when no default may settle it, as when it sends text outside the project.

## Adopting, implementing and alignment

**CORE-ALIGNMENT** *Adopting* Praxevant writes down its instructions and prepares the selected pillars as directives in the project: the main file, the installed files, the records and the owner settings. It changes nothing else, no code, tests, CI, configuration or existing documents, except that a local rule or decision the adoption itself replaces or answers is updated, so that the project never states two answers. Once adoption finishes, the pillars are in effect and are the default for all normal work; no further instruction is needed to start using them. *Implementing* Praxevant is the work that aligns the project with the pillars. A project is *in alignment* while its pillars are adopted and in effect but parts of it do not yet meet them. Alignment is one rule for every pillar alike: reorganizing existing documents into Folio's layout is alignment, as is building Prism's frontend library or a CI check.

- **The alignment item.** While the project is in alignment, the status file holds one alignment item. Where the pillars' project checks did not run, as in a light adoption, it says the project is to be evaluated for alignment. Once they have run, it is the alignment task: what is unaligned, pillar by pillar, kept as planned work in the repository where the project plans there, and in a tracker only where the owner's *Issues and tasks* setting allows creating items. Remove it once the project is aligned. An update that brings new rules adds it back for them.
- **The owner steers it.** The owner decides which parts and pillars are aligned, and in what order. When alignment cannot be finished and verified in one agent run, offer it as a staged plan whose first stage is the planning itself.
- **Normal work aligns what it touches.** Where a task's own change reaches code or documents that are not yet aligned, align those parts within the task, and add the rest to the alignment item instead of widening the change. Alignment never cascades beyond the task.
- **A request to implement means adopt.** A request to implement Praxevant or its pillars is presumed to mean adopting them. Ask, among the essential questions, whether to adopt only or also start implementing now; without an answer, adopt only.
- **Say what alignment involves.** The adoption's final report summarizes in plain words, pillar by pillar, what was adopted and what alignment would involve, so the owner can choose what to align and what to leave out.

## Owner settings

**CORE-SETTINGS** Owner settings are the topics that govern agent work across the whole project, each with the option tables and compiled single-line directives in [owner settings](adoption/owner-settings.md). Every adoption, full or light, installs every owner setting, whichever pillars it adopts and even where the pillar that owns a setting's meaning is not adopted. It installs each at its default without asking, unless the owner states a choice or keeps [their own defaults for every project](adoption/owner-settings.md#your-own-defaults-for-every-project), which each adoption copies into the project, whose own file stays the authority, and lists them all at the end of its final report and in the adoption record, each with whether it was chosen or inferred and the alternatives the owner could choose instead. The class grows: a new setting joins it with a plain-words explanation, options, a default that does no more than finishing commissioned work implies and never grants a reserved approval, compiled lines and an owning rule. The closing list is written for an owner who may not be technical. The settings are: how far agents may work without the owner, how many subagents may run at once, what happens to finished work, who merges it and whether its branch is deleted, which changes outside the project agents may make without asking, whether they fix defects they find outside their task, how deeply they should rework working structure when a broader rewrite pays off, whether they push back on risky ideas unasked, how proactively they propose planning expansions (CORE-EXPANSIONS), what they may change in the project’s issues and task board (COMPASS-TRACKER-ACCESS), and whether a review may fix what it finds. Record each chosen rung as its compiled line with its date and scope in the main file’s owner section, where every task reads it. Without an answer, record the default and mark it inferred. A session- or task-level override ends with that work and never changes the standing answer. When the owner repeats one across tasks, agents offer to record it as a standing directive, which takes effect once the owner confirms. The owner section also lists the decisions the installed files keep for the owner. No setting removes the approval that irreversible actions, public changes and design or product decisions need. **Concord** owns the options and defaults for nine settings: [autonomy](modules/concord/README.md#foundational--authority-and-communication) (CONCORD-ABSENCE), [fan-out](modules/concord/README.md#foundational--authority-and-communication) (CONCORD-FANOUT), [changes outside the project](modules/concord/README.md#foundational--authority-and-communication) (CONCORD-OUTSIDE), [fixing defects outside the task](modules/concord/README.md#foundational--authority-and-communication) (CONCORD-OBSERVATION), [rework depth](modules/concord/README.md#foundational--authority-and-communication) (CONCORD-STEWARD), [candor](modules/concord/README.md#foundational--authority-and-communication) (CONCORD-CANDOR), [delivery](modules/concord/README.md#foundational--version-control-and-publication) (CONCORD-DELIVER), [merging](modules/concord/README.md#foundational--version-control-and-publication) (CONCORD-MERGE), and [reviews](modules/concord/README.md#foundational--authority-and-communication) (CONCORD-REVIEW-FIX). Delivery defaults to committing finished, verified work and pushing it. Merging is separate: with the owner it defaults to leaving the merge to the owner, and under autonomy to merging finished work once its checks pass. Changes outside the project default to asking each time, out-of-task defects default to recording them (with optional rungs to fix bounded defects or fix all defects in named scope, while design or product decisions always wait for the owner), reviews default to reporting without changing anything, candor defaults to pushing back on risky ideas before work builds on them, and rework depth defaults to targeted improvement (guiding existing authority across code, specifications, workflows and comparable work products without overriding scope, architectural rulings, preservation or owner approvals).

## Feedback to Praxevant

**CORE-FEEDBACK** Every adoption asks the owner whether agents may send feedback on Praxevant to Praxevant, and at which level: important only, regular, or none, unless [their own defaults](adoption/owner-settings.md#your-own-defaults-for-every-project) already answer. Ask whichever pillars or parts are adopted, even when Invariant is not. Feedback concerns Praxevant’s rules and adoption material only — never the project’s own rules, code or people. Send nothing until the owner answers. Record the answer and any standing ruling on how feedback is sent in the project’s instructions and follow them until changed. [Invariant’s feedback guide](modules/invariant/feedback.md) owns the question, levels, channel and format.

## Planning expansions

**CORE-EXPANSIONS** An owner setting (CORE-SETTINGS), installed in every adoption, sets how proactively agents propose adjacent scope expansions when planning or completing substantial work: **strict** (default: commissioned scope only; do not add unrequested expansions), **natural** (actively look for 1 natural expansion when planning substantial work, skipping only when genuinely self-contained), or **exploratory** (actively look for 2 natural expansions plus 1 clearly labeled speculative bet when planning substantial work, and propose 1+ grounded natural expansions when completing a meaningful feature or stage where real implementation evidence uncovers a concrete seam or leverage point). Record the rung, chosen or *inferred*, in the main file’s owner section, whichever pillars are adopted. Proposals always remain quarantined as uncommissioned candidates and never auto-execute without explicit owner commissioning. [Compass’s planning rules](modules/compass/README.md#opinionated--planning-expansions) own the tiers, quarantining format and pruning.

## Evolution

Publish umbrella revisions with a pillar inventory, compatibility notes and the scope of composition verification. Pillars change under the one Praxevant revision (CORE-REVISION); each can be adopted, updated and evaluated on its own. Distinguish dependencies used to author or verify a specification from requirements that an adopter must take on. For instance, using Invariant to review Anvil here creates no operational Invariant dependency for an Anvil-only project. Use stable brand-prefixed requirement identifiers (`CORE-*` and `<PILLAR>-*`); see the [identifier migration map](docs/id-migration.md) for pre-brand identifiers. Adoption records and linked requirements make divergences visible. Change and retire rules through [Invariant](modules/invariant/README.md). Releases and pre-release updates that alter installed instructions record per-file normative deltas (for example in [the identifier migration map](docs/id-migration.md#normative-deltas-by-instruction-file) or [the changelog](CHANGELOG.md)) alongside identifier migrations or retirements so existing adopters can update cleanly.

## Retired identifiers

A retired ID is never defined again. Read it in an older profile as its successor, with the change noted here.

| ID | Successor | Retired |
| --- | --- | --- |
| EI-DEV-UI | Prism’s [PRISM-DEV-UI](modules/prism/specification/conformance.md). The development frontend for a project without a user interface is now required by adopting Prism rather than by Foundation. A Foundation-only profile that met EI-DEV-UI keeps its frontend as an ordinary development aid. | 2026-12-12 |
