# Compass

![Compass](../../identity/compass.svg)

**Structured Development Planning** is part of Praxevant’s [**Agent OS Kernel**](../../specification.md#two-sets). It owns scale planning and architectural assurance. Most daily work is a single task or pull request governed by [Concord](../concord/README.md). Adopt Compass when work grows into multi-step plans, dependency gates, multi-stage campaigns, external trackers or recurring system audits.

## Foundational · Planning units

Keep ceremony light on small tasks and scale units only when dependency chains warrant them:

- **COMPASS-UNITS** Treat ordinary changes as features or tasks. Add phases (sized for one agent run ending in a commit) only when splitting helps, subphases inside a phase if needed, a **stage** when a major step sits in a dependency chain (closing with an integration stage), a **campaign** for an ordered chain of stages, a **roadmap** for a broader coordinated direction, and an **audit** for scoped investigation or system assurance.
- **COMPASS-ROADMAP** Maintain at most one active finite roadmap per project containing campaigns and independent work (including audits). Start a successor only when a new coordinated outcome justifies it; standalone features, tasks and audits need no roadmap, and size alone never turns a feature into a stage.
- **COMPASS-DECOMPOSE** Split a task into phases only when it clarifies implementation or verification — never merely because you delegate. Make each phase a working slice through every layer it needs (`CONCORD-WHOLE`). Size each phase for one agent run ending in committed work so a wrong turn or limit costs one phase. Subdivide phases as work grows; stages never nest.
- **COMPASS-IDENTITY** Give planned items stable IDs and human-readable labels, keeping display order separate from real prerequisites so parallel and inserted work keep stable references. Name the ID for what the item is, never for its place in the order: two branches take the same next number, and an insertion shifts the rest. IDs already in use stay.

## Foundational · Readiness, execution and stage closure

- **COMPASS-PLAN** Separate direction and acceptance criteria from implementation discoveries, refining later detail as evidence arrives and recording scope changes explicitly.
- **COMPASS-GATES** Declare explicit prerequisite gates (contract verified, integrated, audited, owner accepted). Let eligible work proceed while recording blockers and independent work.
- **COMPASS-STATE** Track *planned*, *ready*, *in progress*, *blocked*, *implemented*, *awaiting closure* and *closed* distinctly; implementation complete can unlock a contract gate before final closure or owner acceptance.
- **COMPASS-STAGE-CLOSURE** Audit every stage at completion against its criteria, and audit every campaign across the cumulative outcomes of all its stages (duplication, conflicting choices and emergent integration failures). Individually passing stages do not establish campaign integration. See Concord for task-level closure and [CONCORD-REVIEW](../concord/README.md#foundational--delivery-closure-and-review) for fresh falsification reviews.
- **COMPASS-COMPLETE** Verify integrated roadmap outcomes at closure, resolve or explicitly route remaining obligations, and close the roadmap when its own criteria pass.

## Foundational · Deferred matters and audits

- **COMPASS-DEFERRED** Record every required follow-up, unresolved acceptance or deferred obligation with owner, blocking effect and earliest review trigger. Surface active obligations during autonomous work and never treat a required obligation as an optional improvement.
- **COMPASS-INDEX** Keep one discoverable central index of active local plans, deferred matters, out-of-task observations and open questions, showing relevant items when entering an area or resuming work. Move answered questions with their date and ruling to a resolved list, and delete temporary plans or records once obsolete while preserving lasting decisions and audit evidence at their owners.
- **COMPASS-AUDIT** Define scope and intervention authority before auditing. An agent closing its own stage fixes what the closing audit finds; any other audit fixes bounded issues only as the *Reviews* owner setting allows ([CONCORD-REVIEW-FIX](../concord/README.md#foundational--authority-and-communication)); broader remediation needs its own scope and approval, while investigative audits may close after dispositioning findings even when acceptance fails. Record evidence, fixes, remaining items, owners and closure criteria. See the [audit method](audits.md).

## Opinionated · Planning expansions

- **COMPASS-EXPANSIONS** Follow the planning-expansion rung recorded in the main file’s owner section, an owner setting under CORE-EXPANSIONS that every adoption installs (defaulting to *strict* unless the owner selects *natural* or *exploratory*):
  - **Strict (default):** Plan and propose only commissioned scope; route out-of-task defects through `CONCORD-OBSERVATION` and quality rework through `CONCORD-STEWARD`.
  - **Natural:** When planning substantial work (features, phases, stages or roadmaps, not bug fixes or routine chores), actively look for **1 natural expansion** (high-confidence adjacent value compounding the design), skipping only with a one-line reason when the scope is genuinely self-contained.
  - **Exploratory:** When planning substantial work, actively look for **2 natural expansions** plus **1 clearly labeled speculative bet** (stating hypothesis and risk), skipping only with a one-line reason when genuinely self-contained. In addition, when completing a meaningful feature or stage where real implementation evidence uncovers a concrete seam or leverage point, propose **1+ grounded natural expansions** in the plan’s uncommissioned proposals list (`0` is valid when nothing real surfaced; never invent filler on small fixes or minor subtasks).
  - **Quarantine under every rung:** Place every proposed expansion strictly under a labeled **Proposed expansions (uncommissioned)** section (or separate candidate ideas register) with brief rationale and rough cost/risk — never inside active commissioned stages/phases or `COMPASS-DEFERRED` obligations. Never auto-execute proposed expansions under autonomous continuation without explicit owner commissioning (`CONCORD-BOUNDS`), and prune stale or rejected proposals during roadmap/stage review (`COMPASS-INDEX`).

## External trackers

- **COMPASS-TRACKER-RECORDS · Foundational when a tracker is used.** Track campaigns (e.g. Epics), stages, tasks, audits, observations and deferred matters authoritatively without duplicating status files across systems. Store phase execution notes on parent items outside formal tracker lifecycles, and verify links across hybrid setups.
- **COMPASS-TRACKER-STATUS · Opinionated.** Read the board’s real columns and transitions first. Move a stage or campaign item to Testing (or equivalent) when its closing audit starts, back to active work on material defects, and to done once the audit and required acceptances pass — leaving status untouched where no equivalent column exists and leaving already-closed child items closed.
- **COMPASS-TRACKER-HANDOFF · Opinionated.** On closing a tracked item, post a brief comment summarizing what changed and numbered verification steps (start state, actions, expected outcome) — or state how automated checks proved it when manual steps do not apply.

- **COMPASS-TRACKER-ACCESS · Foundational.** Change the project’s issues and task board only as the owner’s *Issues and tasks* setting allows, an [owner setting](../../adoption/owner-settings.md) that every adoption installs, with or without Compass (default: comment on items the work touches and close those finished work resolves). Where it does not allow a change, give the owner the comment or move to make. Never post secrets or personal data.

## Conformance

Trace a planned outcome across dependency gates to stage closure, exercise deferred-matter tracking and tracker rules where applicable, and run an architectural audit with saved disposition records. [Adopting this pillar](adopt/README.md) · [Planning example](example.md).

Licence: part of Praxevant, under [CC0 1.0 or MIT](../../README.md#licence).
