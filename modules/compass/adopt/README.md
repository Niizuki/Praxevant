# Adopt Compass

This folder is for the agent adopting Compass (part of Praxevant’s [**Agent OS Kernel**](../../../specification.md#two-sets)). Read it once in full, never copy it into the project. Installed project files live in [instructions](../instructions/); the [specification](../README.md) and [audit method](../audits.md) settle edge cases.

## Questions for the owner

Ask these together with the adoption’s [questions for the owner](../../../adoption/README.md#questions-for-the-owner) in one batch near the start, giving a recommendation and default for each.

| Question | Ask when | Without an answer |
| --- | --- | --- |
| How proactively should agents propose planning expansions? (`strict`, `natural`, or `exploratory`) | Always (part of the top-level adoption batch; record in `planning.md`, or the owner section when Compass is not adopted) | Strict (commissioned scope only; inferred). |
| What may agents change in the tracker, and may they create or close items? | The project uses a tracker | Agents read it and change nothing. |

## Light adoption

Only when requested as [Light adoption](../../../adoption/README.md#light-adoption). Install [Planning](../instructions/planning.md) and fill in its placeholders (including `Planning expansions`). Leave [Architectural and stage audits](../instructions/audits.md), [Tracker](../instructions/reference/tracker.md), and *Check the project* steps waiting for a full adoption.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [Planning](../instructions/planning.md) | Always | — | Plans, dependency gates, stages/roadmaps, deferred matters, and the central open-records index. |
| [Architectural and stage audits](../instructions/audits.md) | Always | — | Scoped stage/campaign closures, design dispositions, counterfactual reviews, and audit freshness tracking. |
| [Tracker](../instructions/reference/tracker.md) | The project uses Jira or another tracker | Leave it out, and remove the tracker line in Planning. | Authoritative tracker records, status rules, and verification handoff comments. |

## Steps

Work through the [general checklist](general-checklist.md), then finish [this pillar’s steps](checklist.md).
