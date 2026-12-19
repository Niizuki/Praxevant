# Adopt Keystone

This folder is for the agent adopting Keystone (a Praxevant [**Engineering Pillar**](../../../specification.md#two-sets)). Read it once in full, never copy it into the project. Installed project files live in [instructions](../instructions/); the [specification](../README.md) and [artifact rules](../artifacts.md) settle edge cases.

## Questions for the owner

Keystone asks the owner nothing of its own at adoption. The adoption’s [questions for the owner](../../../adoption/README.md#questions-for-the-owner) cover the rest.

## Light adoption

Only when requested as [Light adoption](../../../adoption/README.md#light-adoption). Install [Code boundaries](../instructions/code-boundaries.md) and fill in its placeholders. Leave the `reference/` files and *Check the project* steps waiting for a full adoption.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [Code boundaries](../instructions/code-boundaries.md) | Always | — | Capability boundaries, library adapters, engine configs, and whole-space typed IDs. |
| [Packaging and versions](../instructions/reference/packaging.md) | The project has dependencies or publishes packages | Record as waiting until it holds, or as inapplicable if it never can. | Centralized version management and safe package releases. |
| [Files, templates and queries](../instructions/reference/files-and-queries.md) | Code depends on file, template, or query structures | Record as waiting until it holds, or as inapplicable if it never can. | Typed structural contracts and build/startup checks. |
| [Tools for agents](../instructions/reference/agent-tools.md) | The project exposes operations to external agents (protocol or documented CLI/API) | Record as waiting until it holds, or as inapplicable if it never can. | Accurate capability contracts, parity of auth/audit, and protocol independence. |

## Steps

Work through the [general checklist](general-checklist.md), then finish [this pillar’s steps](checklist.md).
