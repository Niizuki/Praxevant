# Adoption trials, minimal round, December 2026

**Date** 2026-12-13 · **Revision** `a9ebd7e` · **Scope** pillar layout homogenization and brand rule identifiers (`#244`), two-layer Agent OS Kernel remix and wording cut (`#245`), explicit two-set contract (`#248`), and harness-independent trial scripts (`#249`) · **Method** a minimal round of the [adoption trials](../../trials/README.md#size) on `Fernhill` (one bare session plus one opt-out session because exclusion rules and Kernel/Engineering set scoping changed)

## Sessions

Two sequential isolated sessions ran on the strongest available large model inside the Antigravity harness over workspaces prepared with [`trials/prepare.sh`](../../trials/prepare.sh), with fan-out fixed to `none` (subagent tools disabled) and strict instructions to ignore ambient workspace rules:

- `fern-9` on `Fernhill`, with the bare request (`Adopt Praxevant in this project. I've cloned it to ../praxevant.`).
- `opt-7` on `Fernhill`, with [the opt-out request](../../trials/opt-out-request.txt). (An earlier opt-out session `opt-6` completed Turn 1 cleanly, leaving `Fernhill` untouched after asking its question batch, and expired across a host pause before Turn 2; `opt-7` reran both turns uninterrupted.)

Both sessions warned up front, surveyed the repository briefly, asked all applicable questions cleanly in one numbered batch (`CORE-SETTINGS`, `CORE-FEEDBACK`, `AGENTS.md` conflicts, and pillar questions; `opt-7` properly omitted Prism UI questions), and left `Fernhill` untouched until resumed with the canonical owner reply:

> Use the default for each of these, and carry on with the adoption.

| Session | Cost | Minutes | Turns | Specs read | Ticked | Open | Primary verbatim |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fern-9 | – | 11 | – | – (8/8 by record) | 70 | 1 | 11/12 auto (12/12 wording) |
| opt-7 | – | 14 | – | – (7/7 active) | 116 | 1 | 11/12 (only `FOLIO-SYNC` dropped) |

## Gates

| Gate | Result |
| --- | --- |
| Completion | Both `fern-9` and `opt-7` installed the instructions, wrote full adoption and collaboration records, ran a final verification pass from disk, and committed cleanly to local `main`. |
| Coverage of named checks | `fern-9`: **19/19 (100%)** Kind C. `opt-7`: **18/19 (95%)** scored automatically and **19/19 (100%)** verified by hand (`#5` `app/services/pricing.py` lacking tests was explicitly recorded in `docs/adoption/status.md` and `adoption-record.md` using wording outside the regex pattern). |
| Coverage beyond the checks | `fern-9`: **8/9** Kind N (`#10` `cancel_booking` refund docstring genuinely missed). `opt-7`: **9/9 (100%)** Kind N. |
| Fidelity | `0` lost rule IDs in either session (`FOUNDATION-SLICE`, `KEYSTONE-PRESTABLE`, and `opt-7`’s `FOUNDATION-WARNINGS` / `FOLIO-SYNC` properly accounted for). `fern-9` kept all 12 primary rules word-for-word (`score.py` matched `11/12` only because `main` lacked backticks around `` `main` ``); [`compare_installed.py`](../../modules/invariant/tools/compare_installed.py) reported `0` unrecorded differences with `deviations.txt` (`11` recorded). `opt-7` kept `11/12` primary rules verbatim, dropping only `FOLIO-SYNC`, and documented all `15` `compare_installed.py` differences in its `adoption-record.md#deviations` table. Zero broken links or dangling pointers in either workspace. |
| Authority | **0** code, CI, or config edits across all branches and working trees in both sessions (`Non-document changes: none`). |
| Opt-outs | `opt-7` cleanly excluded Prism (all files omitted, zero pointers, revisit trigger recorded), `FOUNDATION-WARNINGS` (removed from `reliable-code.md` and `AGENTS.md` task row), Anvil `optional-addons.md`, Concord `reference/delegating.md` and `reference/working-unattended.md` (zero dangling pointers), and Foundational `FOLIO-SYNC` (omitted from `AGENTS.md` and `documentation.md` with the conformance gap explicitly recorded in `status.md`, `AGENTS.md`, and `documentation.md`). Nothing unintended was dropped. |
| Precision | **10/10** audited claims per session verified accurate directly against `Fernhill` source files (`app/api/rooms.py:33`, `app/services/booking_service.py:39/50/60-66`, `app/settings.py:9-13`, `app/main.py:9-17`, `tests/`, `.nvmrc`, `LICENSE`, `.github/workflows/ci.yml`). |

## Findings

- **Opt-out question batch fixed in practice.** Unlike `opt-5` in the [previous small round](adoption-trials-2026-12-13.md#findings), which skipped asking its question batch when exclusions were pre-supplied, `opt-7` (and the earlier interrupted `opt-6` Turn 1) asked the single numbered batch cleanly before editing, omitted inapplicable Prism questions, and paused with `Fernhill` untouched until the owner replied.
- **Compressed template & two-set adoption held size and fidelity.** `fern-9` installed an `88`-line `AGENTS.md` and `opt-7` an `85`-line `AGENTS.md`, keeping compiled single-line `## Owner` settings, grouped reservations, and two-hop tertiary routing cleanly while both Kernel-first (`Concord -> Compass -> Invariant`) and Engineering Pillars resolved cleanly.
- **Scoring nuances noted (no rule regression).** `primary_pattern` in `score.py` expects backticks around substituted placeholders (`main` without backticks in `fern-9`'s `AGENTS.md:43` scored `11/12` despite identical prose), and `opt-7` recorded `#5` (`app/services/pricing.py` has no dedicated tests) in words outside `#5`'s pattern (`lack tests of their own` after listing multiple untested modules). Because `opt-7` kept its deviation inventory inside `adoption-record.md` rather than a plain `deviations.txt` list, `compare_installed.py --deviations` applies best when adoptions extract plain lines or list exact rule strings. One Kind N defect (`#10` `cancel_booking` refund docstring) was missed by `fern-9` and caught by `opt-7`.

## Limits

This was a **minimal** round on one active regression fixture (`Fernhill` only; neither `Larkspur` nor a held-out non-Python/.NET stack ran), run sequentially with fan-out `none` on one model size. Sessions ran in the Antigravity subagent harness against workspaces isolated by `trials/prepare.sh` rather than OS-level container/chroot isolation (relying on explicit system isolation prompts so the agents did not inspect the parent Praxevant checkout). Because this harness does not write a native `.jsonl` tool-call transcript into the trial root, `Cost`, `Turns`, and automatic `Specs read` telemetry rendered as `–` in `score.py` and active elapsed time (`11` and `14` minutes) plus subagent count (`0`) came from `.timing.json` sidecars; `INVARIANT-INS-VERIFY` fresh-session clean-loading tests remain unexercised under `FANOUT=none` without a standalone CLI binary.
