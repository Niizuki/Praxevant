# Adopt Concord

This folder is for the agent adopting Concord (part of Praxevant’s [**Agent OS Kernel**](../../../specification.md#two-sets)). Read it once in full, never copy it into the project. Installed project files live in [instructions](../instructions/); the [specification](../README.md) settles edge cases.

## Questions for the owner

Do not ask these: install the last column, list it in the final report with how to change it, and record an answer the owner gives anyway, as the adoption’s [questions for the owner](../../../adoption/README.md#questions-for-the-owner) say.

| Question | Ask when | Without an answer |
| --- | --- | --- |
| How familiar is the owner with the stack, how involved do they want to be, and what are their limits? | Never asked | Infer them and record them as inferred in the collaboration record, where the owner can correct them. |

Concord owns the meaning of nine of the [owner settings](../../../adoption/owner-settings.md) under [CORE-SETTINGS](../../../specification.md#owner-settings): autonomy, fan-out, delivery, merging (with branch deletion), changes outside the project, defects outside the task, rework depth, candor, and whether a review may fix what it finds. Every adoption installs them, whether or not it adopts Concord.

## Light adoption

Only when requested as [Light adoption](../../../adoption/README.md#light-adoption). Install [Decisions](../instructions/decisions.md), [Closing work](../instructions/closing-work.md), and [Git and publishing](../instructions/version-control.md) where Git is used, filling in their placeholders; the owner settings and [Delegating and working in parallel](../instructions/reference/delegating.md) are installed as in every adoption.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [Decisions](../instructions/decisions.md) | Always | — | Owner escalation, tool refusals, outside changes, out-of-task defects, and process safety. |
| [Closing work](../instructions/closing-work.md) | Always | — | Vertical completeness, readiness checks, fresh falsification reviews, and review round bounds. |
| [Git and publishing](../instructions/version-control.md) | The project uses Git | Leave it out. | Safe commits, PRs, merges, rewrites, and workspace sweeps. |
| [Delegating and working in parallel](../instructions/reference/delegating.md) | Always, with or without Concord: it is part of the [baseline](../../../specification.md#baseline-and-essential-questions), and costs nothing until a task delegates | Only at the owner’s explicit request. | Scope isolation, target `AGENTS.md` reloading, and fan-out sharing. |
| [Working while the owner is away](../instructions/reference/working-unattended.md) | The owner may allow unattended or standing autonomous runs | Leave it out. | Mandate limits, stop/steer/wind-down handling, and return handoffs. |

## Steps

Work through the [general checklist](general-checklist.md), then finish [this pillar’s steps](checklist.md).
