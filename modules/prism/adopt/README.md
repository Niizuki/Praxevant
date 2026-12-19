# Adopt Prism

This folder is for the agent adopting Prism (a Praxevant [**Engineering Pillar**](../../../specification.md#two-sets)). It is read once, in full, and never copied into the project. The files a project installs are in [instructions](../instructions/). The [specification](../specification/README.md) settles edge cases.

## A project without a user interface

Adopting Prism requires a user interface. A library, command-line tool or service with only an API does not make Prism inapplicable. It adds a lightweight development frontend over one representative workflow, through the same service or application boundary that its existing consumers use, and applies Prism to that frontend. [PRISM-DEV-UI](../specification/conformance.md) is the requirement. In Praxevant’s terms it is an Opinionated default: only the owner can exclude it.

A project gets the same finding whether it starts as a CLI, an API or a library. In an instructions-only adoption, record the missing frontend as setup work awaiting the owner’s approval, with the workflow you propose it should exercise, and give `PRISM-DEV-UI` the status unmet.

## Questions for the owner

Ask these together with the rest of the adoption’s [questions for the owner](../../../adoption/README.md#questions-for-the-owner), in one batch near the start. Give each a recommendation, and use the last column when no answer comes.

| Question | Ask when | Without an answer |
| --- | --- | --- |
| Does the owner want to adopt Prism’s lightweight development frontend (`PRISM-DEV-UI`) or exclude Prism? | The project has no user interface of its own | Adopt Prism and record the development frontend as unmet setup awaiting approval. |
| What look does the owner want? | The project has a user interface, or adds a development frontend, without an established style | Choose a direction that fits the project and record it as an assumption. |

## Light adoption

Only when the owner asks for it, as [Light adoption](../../../adoption/README.md#light-adoption) in Praxevant’s adoption procedure describes. Where the project has screens, install [User interface](../instructions/ui.md) and fill in its placeholders. A project without a user interface defers Prism, and its development frontend, until a full adoption. Leave the other files and the pillar’s *Check the project* steps for a full adoption, and record them as waiting with that trigger.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [User interface](../instructions/ui.md) | Always. A project without a user interface installs it for its development frontend. A project with its own interface replaces the paragraph on the development frontend with one sentence naming that interface, such as “The user interface is the Godot client. [PRISM-DEV-UI]” | — | Typed choices, shared styling, distinct loading, empty and failure states, and keyboard access on every screen. |

## Workflow trace

Use these steps to assess a project against the [v0.2 specification](../specification/README.md):

1. **Pick a complete workflow.** Identify its entry point, success, failure and recovery paths, and operating contexts. A project editor is a useful scale because it combines visual choices, state transitions, and service outcomes.
2. **Trace the existing boundaries.** Find who owns the primitives and shared interactions, where runtime choices are validated, and where infrastructure responses become semantic outcomes. Include generated composition if the workflow uses it.
3. **Record evidence and gaps.** Use the [conformance requirements](../specification/conformance.md) and the [worked claim](../examples/project-editor.md#worked-conformance-claim) to account for each applicable obligation. A UI library can furnish its own evidence. The integrated workflow supplies evidence about composition and actual behavior.
4. **Describe adoption in terms of requirements.** Report which requirements are met, which remain unmet, and why any obligations are inapplicable. Use a scoped conformance claim when the evidence supports every applicable obligation.

## Steps

Work through the [general checklist](general-checklist.md). It sends you to [this pillar’s steps](checklist.md) once the files are installed.
