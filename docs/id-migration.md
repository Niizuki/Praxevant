# Identifier migration map

On **2026-12-13**, Praxevant retired the formal-acronym prefixes (`PX-*`, `P1`–`P8`, `EXE-*`, `VER-*`, `EXC-*`, `CON-*`, `SE-*`, `TSUI-*`, `MEA-*`, `SDP-*`, `EKA-*`, `AEC-*`, `EI-*`, `SIA-*`) in favor of uniform brand prefixes (`CORE-*` for the umbrella and `<PILLAR>-*` for each pillar), and remixed daily execution/review/observation and agent-tool ownership cleanly between **Concord**, **Compass**, and **Keystone**. Use this table when updating an existing adoption record or status list.

The `Scope` column classifies each identifier:

- `instruction`: carried directly in installed task files (`modules/<pillar>/instructions/**`), the [project template](../adoption/templates/project-instructions.md), or [`adoption/owner-settings.md`](../adoption/owner-settings.md).
- `spec-only`: defined in a specification and carried in [adoption checklists](../adoption/README.md) or project collaboration records (`CONCORD-INVOLVEMENT`, `CONCORD-CONSULTATION-STYLE`) rather than installed task files.
- `retired`: withdrawn identifier replaced by a newer brand identifier.

## Normative deltas by instruction file

### 0.2.1

- **Main file:** a `Candor` line under `## Owner` (`CONCORD-CANDOR`, default *risks*; under autonomy pushback is recorded for the owner's return, the recommendation taken and work continued); the reading line asks for each file to be read to its end; the `reliable-code.md` row names files users write, and the `ui.md` row covers text or behavior added to an existing screen.
- [`closing-work.md`](../modules/concord/instructions/closing-work.md): reviewer briefs name the reviewer's task files and hand over the artifact and its contract (`CONCORD-REVIEW`); the ready steps check whether an in-use review is due.
- [`decisions.md`](../modules/concord/instructions/decisions.md): a row for a repeated departure from a setting (`CONCORD-BOUNDS`); a fixed out-of-task defect goes in the change that found it where it belongs there (`CONCORD-OBSERVATION`, #287).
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
| — *(new)* | `CORE-EXPANSIONS` | spec-only |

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

## Concord

| Previous ID | Current ID | Scope |
| --- | --- | --- |
| `AEC-INVOLVEMENT` | `CONCORD-INVOLVEMENT` | spec-only |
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
| `SIA-BOUNDARY` | `INVARIANT-BOUNDARY` | instruction |
| `SIA-FRICTION` | `INVARIANT-FRICTION` | instruction |
| `SIA-FEEDBACK` | `INVARIANT-FEEDBACK` | instruction |
| `SIA-DECLARE` | `INVARIANT-DECLARE` | spec-only |
| `SIA-INS-EXTRACT` | `INVARIANT-INS-EXTRACT` | instruction |
| `SIA-INS-PLACE` | `INVARIANT-INS-PLACE` | instruction |
| `SIA-INS-TRACE` | `INVARIANT-INS-TRACE` | instruction |
| `SIA-INS-COMPOSE` | `INVARIANT-INS-COMPOSE` | instruction |
| `SIA-INS-AUDIENCE` | `INVARIANT-INS-AUDIENCE` | instruction |
| `SIA-INS-VERIFY` | `INVARIANT-INS-VERIFY` | instruction |
