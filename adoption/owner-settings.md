# Owner settings

Owner settings are the topics that govern how agents work across the whole project, and part of the [baseline](../specification.md#baseline-and-essential-questions). Every adoption, full or light, installs every setting in this file into `AGENTS.md` under `## Owner`, whichever pillars it adopts, even where the pillar that owns a setting's meaning is not adopted: agents work under each of them either way. [CORE-SETTINGS]

Install each setting at its default without asking, unless the owner states a choice or keeps [their own defaults](#your-own-defaults-for-every-project), and compile **only that verbatim 1-line directive** (with placeholders filled) so every later session reads live policy instead of unused branches: end a directive the owner chose with `(chosen <date>)` and a default installed without asking with `(inferred <date>)`. The owner changes any setting by saying so.

**The list for the owner.** The adoption's final report ends with one short list of every owner setting, and every pillar decision taken at its default, each with what was installed, whether the owner chose it or it is inferred, the alternatives the owner could choose instead, and how to change it. Write it for an owner who may not be technical, since the defaults matter most to whoever is least likely to change them: give each setting's *In plain words* line, or for a pillar decision the question from its table in everyday words, then the installed option and its alternatives as their plain names, and say that changing one takes only a sentence to an agent, such as “let agents close issues they finish”. Explain any term the owner may not know, such as branch or pull request, in a few words. The adoption record keeps the same list. An update that adds a setting lists it the same way.

**The three zones.** The settings work inside three zones that the main file lists for every project. [CONCORD-BOUNDS] The closing list opens with them, in these words or close to them, so that an owner who reads nothing else knows where they stand:

> - **Agents do on their own:** the work you ask for, saved on a separate branch, with its tests and small upkeep of what it touches, as far as the settings below allow.
> - **Agents ask you first:** what the settings leave to you, such as adding finished work to the main version while you are there; skipping a test; changing their own rules or making an exception to one; deleting work that may matter to someone, anything paid, secret, public or impossible to undo, and big changes nobody asked for.
> - **Agents never do, whatever the settings:** rewrite the history of the project's main version, get around a protection, weaken a test to make it pass, say something was done or checked when it was not, or put passwords and keys in code, logs, commits, issues or pull requests. Only you can change this list.

**The class grows.** A new topic joins it as a section below with an *In plain words* line, its options, a default that does no more than finishing the owner's commissioned work implies and never grants a reserved approval, its compiled lines and the rule that owns its meaning. Adoptions and updates then install it like the others, with no other change to the procedure.

## 1. Autonomy · CONCORD-ABSENCE

*In plain words:* How far agents go without you: whether they stop for your OK at the end of each step of a plan, or carry on while you are away.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **With the owner (default)** | Agent stops for approval at phase or stage ends | `Autonomy: with the owner for <scope>; stop for approval where a phase or stage ends (<chosen <date> / inferred <date>>). [CONCORD-ABSENCE]` |
| **Temporary absence** | Delegated window until an agreed time or condition | `Autonomy: while the owner is away until <time or condition> for <scope>; continue authorized phases/stages and report deferred matters first on return (<chosen <date>>). [CONCORD-ABSENCE]` |
| **Standing autonomy** | Agents advance authorized phases/stages without waiting | `Autonomy: standing for <scope>; advance authorized phases/stages to their stopping conditions and surface deferred matters first on return (<chosen <date>>). [CONCORD-ABSENCE]` |

## 2. Fan-out · CONCORD-FANOUT

*In plain words:* How many helper agents may work at the same time. More is faster but uses more of your plan’s allowance.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **One at a time (default)** | Sequential subagents (e.g. fresh-context reviewer); shares allowance safely | `Fan-out: at most 1 subagent at a time across the whole task, delegates included; report total started (<chosen <date> / inferred <date>>). [CONCORD-FANOUT]` |
| **Some (up to 3)** | Bounded parallelism for independent work | `Fan-out: at most 3 subagents at once across the whole task, delegates included; report total started (<chosen <date>>). [CONCORD-FANOUT]` |
| **Not intentionally limited** | Large parallel tasks where cost is explicitly managed | `Fan-out: not intentionally limited across the whole task; state expensive runs' expected cost first and report total started (<chosen <date>>). [CONCORD-FANOUT]` |
| **None** | Single-agent execution only; record what a subagent would have checked | `Fan-out: none; do all work yourself and record what a fresh reviewer or subagent would have checked (<chosen <date>>). [CONCORD-FANOUT]` |

## 3. Delivery · CONCORD-DELIVER

*In plain words:* What happens to finished work: saved and sent to where the project is hosted, such as GitHub, kept only on this computer, or sent only after you say so.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Commit and push (default)** | Standard repository with remote; open PR where PRs are used | `Delivery: commit finished, verified work, push its branch and open a PR where the project uses PRs (<chosen <date> / inferred <date>>). [CONCORD-DELIVER]` |
| **Commit locally only** | No remote, private local work, or owner pushes manually | `Delivery: commit finished, verified work locally only; do not push without task instruction (<chosen <date>>). [CONCORD-DELIVER]` |
| **Ask before each push** | Owner reviews commits before remote upload | `Delivery: commit finished, verified work locally and ask before pushing (<chosen <date>>). [CONCORD-DELIVER]` |

## 4. Merging and branch deletion · CONCORD-MERGE

*In plain words:* Who puts finished work into the main version of the project, and whether the separate working copy it was built in, its branch, is tidied away afterwards. By default it is left for you while you are working with the agent; agents you allow to work without you add their own finished work once its checks pass. To decide every merge yourself, choose *Ask each time*.

| Merging option | Compiled line for `AGENTS.md` (append the branch clause below) |
| --- | --- |
| **Leave for owner while present (default)** | `Merging: leave your own finished PRs for the owner unless working autonomously (where ready PRs merge once checks pass); never merge others' work or review-requested PRs (<chosen <date> / inferred <date>>).` |
| **Merge when ready** | `Merging: merge your own finished PR once checks pass on the exact commit and required reviews are done; never merge others' work or review-requested PRs (<chosen <date>>).` |
| **Ask each time** | `Merging: ask before merging each finished PR; never merge others' work or review-requested PRs (<chosen <date>>).` |

Append to the Merging line (with `[CONCORD-MERGE]` at the end):
- **Delete merged branch (default, or host auto-deletes):** `Delete merged task branches once merged and nothing builds on them (remove local leftovers if host auto-deletes) (<chosen <date> / inferred <date>>). [CONCORD-MERGE]`
- **Keep merged branch:** `Keep task branches after merge (<chosen <date>>). [CONCORD-MERGE]`

## 5. Changes outside the project · CONCORD-OUTSIDE

*In plain words:* Whether agents may install tools or change settings on your computer, outside this project, without asking you first.

Caches filled by the project’s own commands and scratch work in the temporary folder are never outside changes. Under every option, paid plans, secrets/credentials, public launches/external comms and irreversible outside actions always wait for the owner.

| Option | Compiled line for `AGENTS.md` |
| --- | --- |
| **Ask each time (default)** | `Outside the project: ask before installing tools, editing global settings or writing outside the project/temp folders; stop own processes by PID only, never by name or a tool’s stop-all command (<chosen <date> / inferred <date>>). [CONCORD-OUTSIDE]` |
| **Allowed for named kinds** | `Outside the project: allowed for <kinds>, reporting each change with how to undo it; ask for other outside changes and stop own processes by PID only, never by name or a tool’s stop-all command (<chosen <date>>). [CONCORD-OUTSIDE]` |
| **As you see fit** | `Outside the project: change as needed within tool permissions, reporting each change with how to undo it; stop own processes by PID only, never by name or a tool’s stop-all command (<chosen <date>>). [CONCORD-OUTSIDE]` |

## 6. Defects outside the task · CONCORD-OBSERVATION

*In plain words:* What agents do with a problem they notice that is not part of their task: write it down for you, or fix it.

A defect needing a design or product decision always waits for the owner.

| Option | Compiled line for `AGENTS.md` |
| --- | --- |
| **Record them (default)** | `Defects outside the task: record them as observations without widening the diff (<chosen <date> / inferred <date>>). [CONCORD-OBSERVATION]` |
| **Fix bounded defects** | `Defects outside the task: fix bounded defects in <scope> in the change that found it where it belongs there, such as in the same files and on the same subject, otherwise on its own change; record large, broad or design/product defects (<chosen <date>>). [CONCORD-OBSERVATION]` |
| **Fix all defects** | `Defects outside the task: fix defects found in <scope> in the change that found it where it belongs there, such as in the same files and on the same subject, otherwise on its own change, including broad ones where cause requires redesign; defects needing a design or product decision still wait for the owner (<chosen <date>>). [CONCORD-OBSERVATION]` |

## 7. Rework depth · CONCORD-STEWARD

*In plain words:* How much agents may restructure work that already works when a bigger rewrite would pay off later.

Applies to code, specifications, workflows and comparable work products. Guides how to exercise existing authority; scope, architectural rulings, preservation and owner approvals still apply.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Necessary only** | Keep working structure when a contained change suffices | `Rework depth: necessary only for <scope>; rewrite only when required for correctness or the commissioned outcome and keep working structure where a contained change suffices (<chosen <date>>). [CONCORD-STEWARD]` |
| **Targeted improvement (default)** | Rework shared causes verifiable inside the current task | `Rework depth: targeted improvement for <scope>; rework a shared cause within the current task when long-term gain is concrete and verifiable in scope, and record wider opportunities separately (<chosen <date> / inferred <date>>). [CONCORD-STEWARD]` |
| **Proactive deep rework** | Start substantial rewrites early when evidence shows durable gain | `Rework depth: proactive deep rework for <scope>; start a substantial rewrite at the earliest safe opportunity when evidence shows durable long-term gain, recording affected contracts, rationale, verification and delivery (<chosen <date>>). [CONCORD-STEWARD]` |

- **Scoped split pattern.** Where ordinary work follows a tighter rung (such as *targeted improvement*) while authorized audits or foundational passes hold broader rework authority (*proactive deep rework*), compile both onto one standing line naming each scope boundary:
  `Rework depth: targeted improvement for ordinary tasks (rework verifiable shared causes within the current task, record wider opportunities separately); proactive deep rework during authorized audits and foundational passes under <ruling IDs> (record affected contracts, rationale, verification and delivery) (<chosen <date> / inferred <date>>). [CONCORD-STEWARD]`
- **Proactive deep rework is a standing delegation** within the scope it names: an agent may start such a rewrite without asking again. Where it identifies a substantial rewrite that would widen the active diff past what review of the commissioned task can hold, spawn that rewrite as its own task and pull request rather than widening the active diff.

## 8. Candor · CONCORD-CANDOR

*In plain words:* Whether agents warn you, unasked, when an idea looks risky. You still decide.

Pushback is advice: the owner decides, and no rung loosens what waits for the owner.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Off** | The owner wants only what was asked | `Candor: off; answer what is asked, while rules that require raising a conflict or risk still apply (<chosen <date>>). [CONCORD-CANDOR]` |
| **Risks (default)** | Hear about a risky idea before work builds on it | `Candor: risks; before work builds on a risky idea, push back unasked with the evidence, a recommendation and what you need from the owner, in one short Pushback section at the end of the report; the owner decides, and nothing is reopened without new evidence; under autonomy, record it with the matters for the owner’s return, take your recommendation where it lies within your authority, and continue (<chosen <date> / inferred <date>>). [CONCORD-CANDOR]` |
| **Proactive** | Also want good practices recommended and calcifying commitments challenged | `Candor: proactive; before work builds on a risky idea, push back unasked with the evidence, a recommendation and what you need from the owner; also recommend good practices unasked, and when an invariant, freeze or other stability commitment starts to calcify the design or stall progress, say so with evidence and propose how to relax or version it; put it all in one short Pushback section at the end of the report; the owner decides, changing a commitment still waits for the owner, and nothing is reopened without new evidence; under autonomy, record it with the matters for the owner’s return, take your recommendation where it lies within your authority, and continue (<chosen <date>>). [CONCORD-CANDOR]` |

## 9. Planning expansions · CORE-EXPANSIONS

*In plain words:* Whether agents suggest related improvements beyond what you asked for. A suggestion is never carried out without your go-ahead.

Every proposed expansion is an uncommissioned candidate under every rung: it is never done without the owner's commission.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Strict (default)** | Agents plan and propose only what was commissioned | `Planning expansions: strict; plan and propose only commissioned scope (<chosen <date> / inferred <date>>). [CORE-EXPANSIONS]` |
| **Natural** | Hear about one adjacent expansion that compounds the design | `Planning expansions: natural; when planning substantial work, look for 1 natural expansion, or say in a line why the work is self-contained, and propose it under Proposed expansions (uncommissioned) (<chosen <date>>). [CORE-EXPANSIONS]` |
| **Exploratory** | Also hear a speculative bet and what finished work reveals | `Planning expansions: exploratory; when planning substantial work, look for 2 natural expansions and 1 labeled speculative bet, and when finishing a feature or stage propose the grounded expansions real evidence reveals; put each under Proposed expansions (uncommissioned) (<chosen <date>>). [CORE-EXPANSIONS]` |

## 10. Issues and tasks · COMPASS-TRACKER-ACCESS

*In plain words:* Whether agents may change your list of issues or tasks, such as GitHub Issues or a Jira board: only read it, update and close what their own work finishes, or keep the whole list for you.

Under every option, keep secrets and personal data out of items, and where the setting does not allow a change, give the owner the comment or change to make.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Update what they finish (default)** | Items close when the work that solves them is done | `Issues and tasks: comment on items your work touches and close those your finished work resolves, also through a merged pull request’s closing words such as “Closes #12”; create, edit or close nothing else (<chosen <date> / inferred <date>>). [COMPASS-TRACKER-ACCESS]` |
| **Look only** | You keep the list yourself | `Issues and tasks: read the project’s issues and task board but change nothing, including closing an item through a pull request’s closing words such as “Closes #12” (<chosen <date>>). [COMPASS-TRACKER-ACCESS]` |
| **Manage the list** | Agents keep the list for you | `Issues and tasks: create, edit, move and close items as the work needs, reporting each change (<chosen <date>>). [COMPASS-TRACKER-ACCESS]` |

## 11. Reviews · CONCORD-REVIEW-FIX

*In plain words:* When you ask an agent to review or audit something, whether it only tells you what it finds, or may also fix the small, clear problems.

An agent checking its own unfinished work, the closing audit of its own stage included, is not reviewing and fixes what it finds. A reviewer that agent briefs on it may correct wording that changes no meaning, listed for that agent, under either option, and reports the rest to it.

| Option | When to choose | Compiled line for `AGENTS.md` |
| --- | --- | --- |
| **Report only (default)** | You decide what happens with each finding | `Reviews: report findings and change nothing, unless the task also asks for fixes (<chosen <date> / inferred <date>>). [CONCORD-REVIEW-FIX]` |
| **Fix small findings** | Small, clear problems should not wait for you | `Reviews: fix findings that are small, clear and testable, and report each fix; report the rest, and leave design and product decisions to the owner (<chosen <date>>). [CONCORD-REVIEW-FIX]` |

## Your own defaults for every project

*In plain words:* If you want the same choices in every new project, keep them in one file on your computer, and new adoptions start from it.

The file is `~/.praxevant/defaults.md`, in the home folder of the owner who runs the adoption: compiled lines from this file, one per setting, and optionally the feedback level as `Feedback to Praxevant: <important | regular | none>`. Where it exists, an adoption installs each line in place of that setting's default, marked `(chosen <date>)` with the date of the adoption, and lists in the final report which choices came from it. A feedback level there answers the essential question, so it is not asked. [CORE-SETTINGS]

- What the owner says in the request or later comes first. A line that matches no option here is reported, not installed.
- The project's own main file is the only authority afterwards. Changing the owner's file changes no project, and an update reads it only for settings the update adds.
- Read nothing else from that folder, and create or change the file only when the owner asks, for example “use these choices in my other projects too”. The final report says that this is possible.
- Where several people own the project, use the file only if the owner says so.

## A setting the owner keeps overriding

A session or task override ends with that work. When the owner asks for the same departure from a setting in more than one task, the agent offers to record it as a standing directive in the owner’s words and with its date, even where no option above says it, and records it only once they confirm. [CONCORD-BOUNDS]
