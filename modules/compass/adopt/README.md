# Adopt Compass

This folder is for the agent adopting Compass (part of Praxevant’s [**Agent OS Kernel**](../../../specification.md#two-sets)). Read it once in full, never copy it into the project. Installed project files live in [instructions](../instructions/); the [specification](../README.md) and [audit method](../audits.md) settle edge cases.

## Questions for the owner

Compass asks the owner nothing of its own at adoption. Its planning-expansion and tracker rules read [owner settings](../../../adoption/owner-settings.md) that every adoption installs; the adoption’s [questions for the owner](../../../adoption/README.md#questions-for-the-owner) cover the rest.

## Light adoption

Only when requested as [Light adoption](../../../adoption/README.md#light-adoption). Install [Planning](../instructions/planning.md) and fill in its placeholders.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [Planning](../instructions/planning.md) | Always | — | Plans, dependency gates, stages/roadmaps, deferred matters, and the central open-records index. |
| [Architectural and stage audits](../instructions/audits.md) | Always | — | Scoped stage/campaign closures, design dispositions, counterfactual reviews, and audit freshness tracking. |
| [Tracker](../instructions/reference/tracker.md) | The project uses GitHub issues, Jira or another tracker | Leave it out, and remove the tracker line in Planning and the tracker row in the main file. | Authoritative tracker records, status rules, and verification handoff comments. |

## Steps

Work through the [general checklist](general-checklist.md), then finish [this pillar’s steps](checklist.md).
