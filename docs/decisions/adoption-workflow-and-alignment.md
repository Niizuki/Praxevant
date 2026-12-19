# Adoption workflow and structural alignment

**Date** 2026-12-11 · **Updated** 2026-12-14 · **Status** Accepted

## A bare adoption request installs instructions only

*Recorded 2026-12-11.*

“Adopt Praxevant”, with nothing more, authorizes instructions and records. Setup that changes code, CI or configuration is proposed with the rule it serves and stays unmet until the owner approves it. Ten of eleven sessions in the [unprompted adoption trial](../audits/unprompted-adoption.md) already worked this way. The eleventh added a scheduled CI build that its rule asked for at the time. The owner chose the narrower reading because it keeps a one-line request predictable.

## Adoption asks its questions in one early batch

*Recorded 2026-12-12.*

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

1. **Structural alignment with explicit rework planning ([`Aligning existing structure`](../../adoption/README.md#aligning-existing-structure)):** Adoptions and updates align project files to Praxevant’s paradigm (`AGENTS.md`, `docs/engineering/`, `docs/adoption/`, domain-proximate topical documents and unnumbered decision files, and a structured archive). Where full reorganization is disproportionate during an initial instructions-only pass (such as a deeply divergent layout, custom instruction compiler, monolithic or numbered decision log, or root document sprawl), agents install instructions and records safely without breaking existing guards, write an explicit realignment plan, and queue it as a high-priority follow-up for a dedicated rework run unless the owner grants an explicit exception.
2. **Remaining update edges:** Repaired broken historical links (`reference/audits.md` → `audits.md`), copied helper scripts (`list_instruction_reads.py`), `collaboration.md` IDs (`CONCORD-INVOLVEMENT`, `CONCORD-CONSULTATION-STYLE`), `docs/` code-span collisions, worker/harness limits when spawning a fresh reviewer is unavailable, `(inferred <date>, awaiting owner confirmation)` formatting in [`adoption/owner-settings.md`](../../adoption/owner-settings.md), `changing remotes` / `destructive or externally consequential checks` in [`project-instructions.md`](../../adoption/templates/project-instructions.md), placeholder wrapping of the single-/partial-pillar author note, and `--ignore-placeholders` in [`compare_installed.py`](../../modules/invariant/tools/compare_installed.py) so conforming installs can exit `0`.
