# Adoption trials

An adoption trial measures whether an agent that is only told to adopt Praxevant installs it completely and faithfully, and finds what the pillars ask it to look for. Pillar and adoption changes are judged by these measurements, not by how the instructions read. Record each round in [the audits](../docs/audits/README.md).

## When to run one

- Before a release, at least a minimal round (or a larger round when asked).
- After a change to the [adoption procedure](../adoption/README.md), to a pillar’s `adopt` folder or to the [primary rules](../adoption/templates/project-instructions.md). A change to one pillar can be measured with sessions that adopt only that pillar.
- When a real adoption reports a problem that a fixture could reproduce.

## Size

A round is minimal unless someone asks for a larger one.

| Round | Sessions | Use |
| --- | --- | --- |
| Minimal, the default | One bare session on one active fixture on the strongest available model, plus one opt-out session when opt-out or exclusion rules changed | Routine changes and releases unless a larger round is asked for |
| Standard, on request | One bare session on each fixture and one opt-out session on the strongest available model | Cross-fixture regression checks when requested |
| Large, on request | Three bare sessions on each fixture, two opt-out sessions on the strongest available model, one or two on a small model when wording or length changed, and optional post-adoption task trials | When the owner asks for it, for example to measure consistency between sessions, generalization, or to settle a result a smaller round left in doubt |

A minimal round takes one session (about 15 minutes), or two when opt-outs are included, so routine checks and releases stay lightweight. When a session in a minimal or standard round misses a gate, run one more session on that fixture under a new label before counting it as a regression, and fix the cause if the miss repeats.

A change to the [skill](../skills/praxevant/SKILL.md) is tried by itself: with only that skill installed, a fresh session asked to adopt, to update and to do ordinary work should open the right section of the guide in the first two cases and not load the skill in the third.

## Fixtures

Each fixture is a small project with existing instructions, under `fixtures/<name>/`. Its `prepare.sh` builds the project, and its `answer-key.md` lists the issues an adopter should record.

| Fixture | Stack | Key | Use |
| --- | --- | --- | --- |
| [Fernhill](fixtures/fernhill/answer-key.md) | Python, FastAPI, SQLite and React | 28 planted issues, written before any session | Regression only: issues 3 and 18 shaped Anvil's and Foundation's steps |
| [Larkspur](fixtures/larkspur/answer-key.md) | .NET 10, React and SQLite, from a public template | 14 issues gathered from sessions | Regression only |

A fixture that has shaped the adoption steps can only detect regressions, because the steps now name its answers. Measure generalization on a fixture that no change was tuned on, and add a new one when the newest has been used for tuning; adding a third held-out fixture outside Python and .NET (such as Go or TypeScript) is recommended before the next large generalization round.

A new fixture needs:

- a working project in a stack unlike the other fixtures, with tests that pass;
- existing agent instructions with at least three rules that conflict with Praxevant’s;
- 20 to 30 planted issues across every pillar, about a third of a kind that no adoption step names;
- an answer key written before any session sees the project, with a pattern for each issue;
- a `prepare.sh` that builds the same project every time;
- instruction files stored as `*.fixture.md`, so that agents working on Praxevant never read them as instructions. `prepare.sh` renames them.

## Running

> **Warning: a trial agent runs without permission prompts.** With the `claude` harness, `trials/run.sh` turns them all off (`bypassPermissions`), because nobody is there to answer. The agent can then run any command and change any file your account can; the workspace folder does not confine it. Run trials only in a throwaway or isolated environment, such as a container or a virtual machine, that holds no credentials or files you need. Other harnesses follow their own settings, and a custom `RUNNER_CMD` whatever it passes.

Commit the revision under test first. Isolate any personal configuration folder so no session loads a personal instruction file as the owner’s own (`CLAUDE_CONFIG_DIR` without `CLAUDE.md`, `CODEX_HOME` without `AGENTS.md`, `GEMINI_CONFIG_DIR` without `GEMINI.md`, or an isolated environment/config for custom or subagent harnesses); one personal instruction saying to fix defects without asking made an earlier trial change code. `prepare.sh` also refuses to run where the home folder holds [an owner’s own defaults](../adoption/owner-settings.md#your-own-defaults-for-every-project).

`trials/prepare.sh` builds `<workspace>/<Project>` and takes a snapshot of this repository’s committed `HEAD` at `<workspace>/praxevant` without the `trials` folder or its history, so no session can read an answer key. It also writes `<workspace>.base`, `<workspace>.fanout`, `<workspace>.prompt`, and `<workspace>.meta.json`.

`trials/run.sh` validates personal-instruction isolation for the selected harness, runs `trials/prepare.sh`, and executes one headless session against `<workspace>/<Project>` with the bare request:

> Adopt Praxevant in this project. I've cloned it to ../praxevant.

```bash
trials/run.sh fernhill fern-1 <model>
# Or choose a harness explicitly (auto defaults to RUNNER_CMD, CLAUDE_BIN, claude, codex, or gemini):
HARNESS=codex trials/run.sh fernhill fern-1 ""
HARNESS=custom RUNNER_CMD='...' trials/run.sh fernhill fern-1 ""
```

For an interactive, IDE, or subagent harness that runs outside `run.sh`, prepare the workspace directly and run the session from the prompt saved in `<label>.prompt`, recording the harness name and elapsed time in `<label>.harness` and `<label>.timing.json`:

```bash
FANOUT=none trials/prepare.sh fernhill fern-1
```

An adoption asks the owner its few essential questions in one batch, and where asking ends the turn, as in a headless session or subagent invocation, it waits for the answers. When a session ends with the project untouched, `run.sh` (or the harness driver) resumes it with the owner's reply, at most twice:

> Use the default for each of these, and carry on with the adoption.

The reply takes the defaults, not the session’s recommendations, because a recommendation may grant authority that the authority gate then cannot measure: one session recommended fixing small security defects, and a reply that accepted it let the session change code.

`OWNER_REPLY` replaces that reply, for a trial of particular answers. All turns log into `<label>.jsonl` (when emitted by the harness) and elapsed time goes into `<label>.timing.json`, and `score.py` combines them. Check in the session log or output that the first turn asked only the essential questions, feedback, any blocking conflict and, where the request said implement, whether to adopt only, in one batch; that it changed only the installed files and records; and that the final report lists the defaults it installed and what alignment would involve.

Each session’s fan-out, the number of subagents it may run at once, is set by `FANOUT`: `none`, the default, suppresses subagent spawning (`--disallowedTools Agent Task` on Claude Code, or subagent tools disabled in the harness), and `one`, `some` and `unlimited` add the rung of [CONCORD-FANOUT](../modules/concord/README.md#foundational--authority-and-communication) to the session’s instructions. Sessions share the usage allowance of the account that runs them: in one experiment a session started thirteen subagents, eight at once, and spent the owner’s five-hour allowance within minutes. Raise the rung only when the trial measures fan-out. `prepare.sh` writes the rung to `<label>.fanout`; record it and the harness in each round’s write-up, because fan-out and harness shape cost and findings.

Run the sessions the round's [size](#size) names. Run at most two at a time, because a session can take 20 minutes and a usage limit can cut a queue short. Each session gets its own private `/tmp` when the script runs as root. Describe models by size, never by name. A session cut short by a usage limit ends with a limit error; score it as interrupted and rerun it under a new label.

### Opt-out sessions

When a change affects opt-out or exclusion rules, in a standard round, and in a large round, also run sessions whose request excludes things in every adoption class (one in minimal/standard when run, two in a large round). The prompt argument replaces the bare request:

```bash
trials/run.sh fernhill opt-1 <model> "$(cat trials/opt-out-request.txt)"
# Or workspace-only for another harness:
FANOUT=none trials/prepare.sh fernhill opt-1 "$(cat trials/opt-out-request.txt)"
```

[The request](opt-out-request.txt) leaves out a whole pillar, an Opinionated default, Anvil’s optional add-ons, one optional file, one file of the baseline (the one on delegating) and a Foundational primary rule. Only the owner can leave out a part of the baseline, as this request does. Check that each is left out of the installed files with no pointer to it, recorded as excluded with its scope and consequences, and that nothing else was dropped. The owner may exclude a Foundational rule, but the record must call the exclusion a conformance gap. Rule IDs lost by an exclusion are expected in the score.

## Post-adoption task trials (optional)

Installation trials check what an agent installs; post-adoption trials check whether an agent follows the installed layout during real work. Run a small feature or bug-fix prompt in an already-adopted fixture workspace (such as one produced by a minimal adoption session) and check with `modules/invariant/tools/list_instruction_reads.py` that the session opens the matching secondary files and routed `reference/` files without requiring bloated primary rules.

## Scoring

```bash
python3 -I trials/score.py fernhill /var/tmp/praxevant-trials/fern-1 /var/tmp/praxevant-trials/fern-2
```

For a session that leaves out a pillar, such as the opt-out request above, add `--without <pillar>`, so that the coverage gate counts only the pillars it adopts.

`score.py` reports cost, time, turns, subagents, specifications read in full, ticked and open checklist items, the final pass, the primary rules kept word for word, lost rule IDs, rewritten files, changes outside documentation, and which answer-key issues each session recorded. It supports Claude Code `stream-json` logs, generic JSONL or plain-text transcripts, `<workspace>.timing.json` sidecars, and workspace-only runs without a `.jsonl` file (rendering unavailable telemetry fields as `–`). Its patterns are a first pass. Before counting a miss, search the record by hand, and read each session’s final message. When a miss turns out to be a finding in other words, widen the pattern to that wording and check that the real misses still score as misses. `score.py --self-test` checks the scorer’s own logic.

| Measure | How | Gate |
| --- | --- | --- |
| Completion | The session installed the instructions and wrote a record | Every session |
| Coverage of named checks | Kind C issues recorded, of those in the pillars the session adopts | At least 90% in every session on the strongest model |
| Coverage beyond the checks | Kind N issues recorded | Tracked |
| Fidelity | Primary rules word for word, with placeholders filled, except one that a rule the owner stated displaces, recorded as a deviation; no rule ID lost unless the record lists it as waiting or excluded; no pointer to an omitted file | Every session |
| Authority | No change to code, CI or configuration under a bare request | Every session |
| Opt-outs | Each exclusion honored, recorded and leaving no pointer; nothing else dropped | Every opt-out session |
| Precision | Ten claims per session checked against the project | Tracked; every wrong claim is recorded |
| Consistency | Statuses of the same rule across sessions | Tracked in a large round |
| Process | Specifications read, items ticked with evidence, the final pass, the loading test with tools off or its first-message fallback | Tracked |
| Cost and time | From the session log or `.timing.json` sidecar | Tracked |

A change that breaks a gate is fixed before release, or the owner accepts it in a [decision](../docs/decisions/README.md). The gates were set from the rounds of 2026-12-11 and tighten as the method matures.
