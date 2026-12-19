# Owner settings

Adopting **full Praxevant**, the **Agent OS Kernel**, or **Concord** installs all eight standing settings into `AGENTS.md` under `## Owner`. Standalone adoption of **Engineering Pillars** (or **Compass**/**Invariant** without **Concord**) installs only the operational settings relevant to that workflow, unless the owner opts in to the Agent OS Kernel.

Ask once during adoption, then compile **only the chosen verbatim 1-line directive** (with placeholders filled) so every later session reads live policy instead of unused branches: end owner-confirmed directives with `(chosen <date>)` and unconfirmed defaults queued in `status.md` with `(inferred <date>, awaiting owner confirmation)`. [CORE-SETTINGS]

## 1. Autonomy · CONCORD-ABSENCE

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **With the owner (default)** | Agent stops for approval at phase or stage ends | `Autonomy: with the owner for <scope>; stop for approval where a phase or stage ends (<chosen <date> / inferred>). [CONCORD-ABSENCE]` |
| **Temporary absence** | Delegated window until an agreed time or condition | `Autonomy: while the owner is away until <time or condition> for <scope>; continue authorized phases/stages and report deferred matters first on return (<chosen <date>>). [CONCORD-ABSENCE]` |
| **Standing autonomy** | Agents advance authorized phases/stages without waiting | `Autonomy: standing for <scope>; advance authorized phases/stages to their stopping conditions and surface deferred matters first on return (<chosen <date>>). [CONCORD-ABSENCE]` |

## 2. Fan-out · CONCORD-FANOUT

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **One at a time (default)** | Sequential subagents (e.g. fresh-context reviewer); shares allowance safely | `Fan-out: at most 1 subagent at a time across the whole task, delegates included; report total started (<chosen <date> / inferred>). [CONCORD-FANOUT]` |
| **Some (up to 3)** | Bounded parallelism for independent work | `Fan-out: at most 3 subagents at once across the whole task, delegates included; report total started (<chosen <date>>). [CONCORD-FANOUT]` |
| **Not intentionally limited** | Large parallel tasks where cost is explicitly managed | `Fan-out: not intentionally limited across the whole task; state expensive runs' expected cost first and report total started (<chosen <date>>). [CONCORD-FANOUT]` |
| **None** | Single-agent execution only; record what a subagent would have checked | `Fan-out: none; do all work yourself and record what a fresh reviewer or subagent would have checked (<chosen <date>>). [CONCORD-FANOUT]` |

## 3. Delivery · CONCORD-DELIVER

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Commit and push (default)** | Standard repository with remote; open PR where PRs are used | `Delivery: commit finished, verified work, push its branch and open a PR where the project uses PRs (<chosen <date> / inferred>). [CONCORD-DELIVER]` |
| **Commit locally only** | No remote, private local work, or owner pushes manually | `Delivery: commit finished, verified work locally only; do not push without task instruction (<chosen <date>>). [CONCORD-DELIVER]` |
| **Ask before each push** | Owner reviews commits before remote upload | `Delivery: commit finished, verified work locally and ask before pushing (<chosen <date>>). [CONCORD-DELIVER]` |

## 4. Merging and branch deletion · CONCORD-MERGE

| Merging option | Compiled line for `AGENTS.md` (append the branch clause below) |
| --- | --- |
| **Leave for owner (default with owner)** | `Merging: leave your own finished PRs for the owner unless working autonomously (where ready PRs merge once checks pass); never merge others' work or review-requested PRs (<chosen <date> / inferred>).` |
| **Merge when ready** | `Merging: merge your own finished PR once checks pass on the exact commit and required reviews are done; never merge others' work or review-requested PRs (<chosen <date>>).` |
| **Ask each time** | `Merging: ask before merging each finished PR; never merge others' work or review-requested PRs (<chosen <date>>).` |

Append to the Merging line (with `[CONCORD-MERGE]` at the end):
- **Delete merged branch (default, or host auto-deletes):** `Delete merged task branches once merged and nothing builds on them (remove local leftovers if host auto-deletes) (<chosen <date> / inferred>). [CONCORD-MERGE]`
- **Keep merged branch:** `Keep task branches after merge (<chosen <date>>). [CONCORD-MERGE]`

## 5. Changes outside the project · CONCORD-OUTSIDE

Caches filled by the project’s own commands and scratch work in the temporary folder are never outside changes. Under every option, paid plans, secrets/credentials, public launches/external comms and irreversible outside actions always wait for the owner.

| Option | Compiled line for `AGENTS.md` |
| --- | --- |
| **Ask each time (default)** | `Outside the project: ask before installing tools, editing global settings or writing outside the project/temp folders; stop own processes by PID only, never by name or a tool’s stop-all command (<chosen <date> / inferred>). [CONCORD-OUTSIDE]` |
| **Allowed for named kinds** | `Outside the project: allowed for <kinds>, reporting each change with how to undo it; ask for other outside changes and stop own processes by PID only, never by name or a tool’s stop-all command (<chosen <date>>). [CONCORD-OUTSIDE]` |
| **As you see fit** | `Outside the project: change as needed within tool permissions, reporting each change with how to undo it; stop own processes by PID only, never by name or a tool’s stop-all command (<chosen <date>>). [CONCORD-OUTSIDE]` |

## 6. Defects outside the task · CONCORD-OBSERVATION

A defect needing a design or product decision always waits for the owner.

| Option | Compiled line for `AGENTS.md` |
| --- | --- |
| **Record them (default)** | `Defects outside the task: record them as observations without widening the diff (<chosen <date> / inferred>). [CONCORD-OBSERVATION]` |
| **Fix bounded defects** | `Defects outside the task: fix bounded defects in <scope> in the change that found it where it belongs there, such as in the same files and on the same subject, otherwise on its own change; record large, broad or design/product defects (<chosen <date>>). [CONCORD-OBSERVATION]` |
| **Fix all defects** | `Defects outside the task: fix defects found in <scope> in the change that found it where it belongs there, such as in the same files and on the same subject, otherwise on its own change, including broad ones where cause requires redesign; defects needing a design or product decision still wait for the owner (<chosen <date>>). [CONCORD-OBSERVATION]` |

## 7. Rework depth · CONCORD-STEWARD

Applies to code, specifications, workflows and comparable work products. Guides how to exercise existing authority; scope, architectural rulings, preservation and owner approvals still apply.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Necessary only** | Keep working structure when a contained change suffices | `Rework depth: necessary only for <scope>; rewrite only when required for correctness or the commissioned outcome and keep working structure where a contained change suffices (<chosen <date>>). [CONCORD-STEWARD]` |
| **Targeted improvement (default)** | Rework shared causes verifiable inside the current task | `Rework depth: targeted improvement for <scope>; rework a shared cause within the current task when long-term gain is concrete and verifiable in scope, and record wider opportunities separately (<chosen <date> / inferred>). [CONCORD-STEWARD]` |
| **Proactive deep rework** | Start substantial rewrites early when evidence shows durable gain | `Rework depth: proactive deep rework for <scope>; start a substantial rewrite at the earliest safe opportunity when evidence shows durable long-term gain, recording affected contracts, rationale, verification and delivery (<chosen <date>>). [CONCORD-STEWARD]` |

- **Scoped split pattern.** Where ordinary work follows a tighter rung (such as *targeted improvement*) while authorized audits or foundational passes hold broader rework authority (*proactive deep rework*), compile both onto one standing line naming each scope boundary:
  `Rework depth: targeted improvement for ordinary tasks (rework verifiable shared causes within the current task, record wider opportunities separately); proactive deep rework during authorized audits and foundational passes under <ruling IDs> (record affected contracts, rationale, verification and delivery) (<chosen <date> / inferred>). [CONCORD-STEWARD]`
- **Separate pull requests under proactive deep rework.** Where uniform *proactive deep rework* identifies a substantial rewrite that would widen the active diff past what review of the commissioned task can hold, spawn that rewrite as its own task and pull request rather than widening the active diff.

## 8. Candor · CONCORD-CANDOR

Pushback is advice: the owner decides, and no rung loosens what waits for the owner.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Off** | The owner wants only what was asked | `Candor: off; answer what is asked, while rules that require raising a conflict or risk still apply (<chosen <date>>). [CONCORD-CANDOR]` |
| **Risks (default)** | Hear about a risky idea before work builds on it | `Candor: risks; before work builds on a risky idea, push back unasked with the evidence, a recommendation and what you need from the owner, in one short Pushback section at the end of the report; the owner decides, and nothing is reopened without new evidence; under autonomy, record it with the matters for the owner’s return, take your recommendation where it lies within your authority, and continue (<chosen <date> / inferred>). [CONCORD-CANDOR]` |
| **Proactive** | Also want good practices recommended and calcifying commitments challenged | `Candor: proactive; before work builds on a risky idea, push back unasked with the evidence, a recommendation and what you need from the owner; also recommend good practices unasked, and when an invariant, freeze or other stability commitment starts to calcify the design or stall progress, say so with evidence and propose how to relax or version it; put it all in one short Pushback section at the end of the report; the owner decides, changing a commitment still waits for the owner, and nothing is reopened without new evidence; under autonomy, record it with the matters for the owner’s return, take your recommendation where it lies within your authority, and continue (<chosen <date>>). [CONCORD-CANDOR]` |

## A setting the owner keeps overriding

A session or task override ends with that work. When the owner asks for the same departure from a setting in more than one task, the agent offers to record it as a standing directive in the owner’s words and with its date, even where no option above says it, and records it only once they confirm. [CONCORD-BOUNDS]

## Scope by adoption set

- **Full Praxevant, Agent OS Kernel, or Concord:** Install all eight standing settings.
- **Standalone Engineering Pillars (or Compass/Invariant without Concord):** Install only the operational settings affecting that workflow (typically `Delivery`, `Outside the project`, `Defects outside the task`, and `Rework depth` when editing code/specs or running checks; `Fan-out` when starting subagents), or all eight if the owner opts into the Agent OS Kernel.
