# Instruction architecture

**Date** 2026-12-10 · **Updated** 2026-12-21 · **Status** Accepted

## Instructions by task and priority

*Recorded 2026-12-10.*

Adopted instructions are organized by task, because an agent knows what it is doing but not which pillar that belongs to. Each rule has a [priority](../../specification.md#rule-priority) that decides how prominent it is. Each file belongs to one pillar, so a selection of pillars is a selection of files. The [trial](../audits/trial-adoption.md) showed why: agents missed a file, and a paraphrased rule lost its force.

## Instructions live in AGENTS.md

*Recorded 2026-12-11.*

Adopted instructions go in `AGENTS.md`, the shared convention that most agents read. The Claude Code sessions that work on this repository receive it at startup. A tool-specific file is added only when a tool the project uses demonstrably ignores `AGENTS.md`, and it only points there. One adopter in the [unprompted adoption trial](../audits/unprompted-adoption.md) added a `CLAUDE.md` on the belief that Claude Code reads nothing else. That belief was not verified, and two copies of the rules would drift.

## Adoption material is kept apart from installed instructions

*Recorded 2026-12-11.*

Each pillar has two folders. `instructions` holds only what a project installs and every agent reads at the start of a task, so it stays short and organized by task. `adopt` holds what the adopting agent reads once, in full: a decision table saying when to install each file and why, a general checklist and the pillar's own steps. [SIA-INS-AUDIENCE](../../modules/invariant/instructions.md) states the difference.

The general checklist is the same for every pillar. Its original is `adoption/general-checklist.md`, and each pillar keeps an identical copy so that it can be adopted alone. That repeats text, which one authoritative home per rule normally forbids. The copies are allowed because CI fails when one differs from the original, so they cannot drift. Agents also followed steps written in front of them more reliably than steps behind a link in the [unprompted adoption trial](../audits/unprompted-adoption.md). A pillar that needs a different step adds it to its own steps and never edits its copy.

## Live adoption items live in a short status file

*Recorded 2026-12-12.*

The adoption record is history for people. What agents consult during ordinary tasks goes in a short status file named in the main file, and that file is held to the length of installed instructions. It holds items not adopted, unmet items, open questions and the date of the last in-use review. In one adopter's trials every fresh agent read a 2,400-line record six to ten times (#148). The in-use evaluation later dropped per-task notes altogether (#164).

## Compiled owner settings, two-hop routing, and pillar-scoped primaries

*Updated 2026-12-13.*

Keeping Praxevant's full guarantees intact while cutting per-session reading load required structural compression rather than omitting rules:

1. **Compiled single-line settings.** Full option tables and multi-rung choices live in [owner settings](../../adoption/owner-settings.md); the template's `## Owner` section carries only the one chosen compiled directive per setting (`[CONCORD-ABSENCE]`, `[CONCORD-FANOUT]`, `[CONCORD-DELIVER]`, `[CONCORD-MERGE]`, `[CONCORD-OUTSIDE]`, `[CONCORD-OBSERVATION]`, plus `[CONCORD-STEWARD]`).
2. **Grouped reservations and 2-hop tertiary routing.** `Waits for the owner` keeps all non-overridable reservations under a few concise grouped bullets, between the other two [decision zones](owner-settings-and-authority.md#three-decision-zones), and child tertiary `reference/` files are routed directly from their same-pillar secondary file (`testing.md`, `planning.md`, `code-boundaries.md`, `reliable-code.md`), trimming the main template's `Needed less often` table from 15 rows to 7 standalone tertiary files. `tools/check_spec.py` verifies reachability across both hops.
3. **Pillar-scoped primaries and optional harness adapters.** Projects adopting only selected pillars keep the primary rules of the [baseline](../../specification.md#baseline-and-essential-questions) and only the other `## Always` primary bullets owned by those pillars. Harnesses supporting path-scoped pointers or hooks may use zero-duplication pointer files configured during adoption, keeping `AGENTS.md` and `docs/engineering/` single-source.
