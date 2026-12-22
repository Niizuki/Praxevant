# Adoption trials

**Date** 2026-12-11 · **Updated** 2026-12-21 · **Status** Accepted

## Adoption is measured with seeded trials

*Recorded 2026-12-11.*

Changes to adoption material are judged by [adoption trials](../../trials/README.md): isolated sessions that get only a bare request to adopt, on small projects whose issues are listed in an answer key the sessions never see. Reading the instructions cannot show whether agents carry them out, and four rounds of the [unprompted adoption trial](../audits/unprompted-adoption.md) found gaps that review had not. A fixture whose findings shaped the adoption steps detects only regressions afterwards, so generalization is measured on a fixture no change was tuned on. The trials cost real money, a few dollars per session at list prices, which the owner accepts as the price of knowing that each pillar will be implemented in full.

## Minimal trial rounds are the default for releases

*Updated 2026-12-13 (superseding [the earlier small-round default](../archive/decisions/small-trial-rounds-default.md)).*

Running multiple fixtures per change adds cost that slows iteration. At the owner’s direction, [the trials guide](../../trials/README.md#size) shrinks the default round from `small` (every fixture plus opt-out) to `minimal`: one bare session on one active fixture on the strongest available model, plus one opt-out session when exclusion rules change. `Standard` (one per fixture plus opt-out) and `large` (three per fixture, two opt-out, small-model checks, optional post-adoption task runs) remain available on request.

## Harness-independent adoption trials

*Updated 2026-12-13.*

At the owner’s direction, [the trial runner and workspace builder](../../trials/README.md#running) are decoupled from any single CLI harness: `trials/prepare.sh` isolates the fixture and sanitized Praxevant snapshot into `<workspace>` (writing `.base`, `.fanout`, `.prompt`, and `.meta.json`), `trials/run.sh` selects among `claude`, `codex`, `gemini`, or `custom` (`RUNNER_CMD`) with per-harness personal-instruction guards and `.timing.json` recording, and `trials/score.py` handles Claude `stream-json`, generic JSONL/text logs, `.timing.json` sidecars, or workspace-only runs without a `.jsonl` transcript (`7/7` self-tests passing).

## Excluded pillars and the coverage gate

**2026-12-19.** In the [minimal round of 2026-12-19](../audits/adoption-trials-2026-12-19.md), both opt-out sessions, whose request excludes Prism, missed only Prism's UI issues and scored 17 and 16 of 19 named checks, below the 90% gate; every other gate passed. A session that honors an exclusion does not run that pillar's checks, while an earlier session had found the issues by going beyond its scope. The owner accepted the miss for 0.2.1. **Settled 2026-12-21:** the owner chose to count only the named checks of the pillars a session adopts, over having adoption note obvious defects in an excluded pillar's area, because leaving a pillar out is a choice to respect. `score.py --without <pillar>` leaves its issues out.
