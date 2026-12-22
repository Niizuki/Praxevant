# Adopt Prism

This folder is for the agent adopting Prism (a Praxevant [**Engineering Pillar**](../../../specification.md#two-sets)). It is read once, in full, and never copied into the project. The files a project installs are in [instructions](../instructions/). The [specification](../specification/README.md) settles edge cases.

## Every project

Prism applies to every project, even a small app, whether or not it has a user interface yet. It establishes a frontend library, the shared typed tokens and components screens are built from, and a project without a user interface of its own, such as a library, a command-line tool or a service with only an API, gets small development frontends over its command-line and service entry points, starting with one representative workflow and reaching it through the same boundary its existing consumers use. [PRISM-DEV-UI](../specification/conformance.md) is the requirement. A project without a frontend is no reason to leave Prism out ([alignment](../../../adoption/README.md#alignment)).

Adoption installs Prism’s instructions and records the frontend library and the development frontends as unmet in the alignment item, with the workflow you propose the first one should exercise. Implementing Praxevant builds them.

## Questions for the owner

Do not ask these: install the last column, list it in the final report with how to change it, and record an answer the owner gives anyway, as the adoption’s [questions for the owner](../../../adoption/README.md#questions-for-the-owner) say.

| Question | Ask when | Without an answer |
| --- | --- | --- |
| What look does the owner want? | The project has no established style | Choose a direction that fits the project and record it as an assumption. |

## Light adoption

Only when the owner asks for it, as [Light adoption](../../../adoption/README.md#light-adoption) in Praxevant’s adoption procedure describes. Install [User interface](../instructions/ui.md) and fill in its placeholders, and record the frontend library and, without a user interface, the development frontends in the alignment item.

## Decision table

| File | Install when | Otherwise | Why |
| --- | --- | --- | --- |
| [User interface](../instructions/ui.md) | Always. A project without a user interface installs it for its frontend library and development frontends. A project with its own interface replaces the paragraph on the development frontend with one sentence naming that interface, such as “The user interface is the Godot client. [PRISM-DEV-UI]” | — | Typed choices, shared styling, distinct loading, empty and failure states, and keyboard access on every screen. |

## Workflow trace

Use these steps to assess a project against the [specification](../specification/README.md):

1. **Pick a complete workflow.** Identify its entry point, success, failure and recovery paths, and operating contexts. A project editor is a useful scale because it combines visual choices, state transitions, and service outcomes.
2. **Trace the existing boundaries.** Find who owns the primitives and shared interactions, where runtime choices are validated, and where infrastructure responses become semantic outcomes. Include generated composition if the workflow uses it.
3. **Record evidence and gaps.** Use the [conformance requirements](../specification/conformance.md) and the [worked claim](../examples/project-editor.md#worked-conformance-claim) to account for each applicable obligation. A UI library can furnish its own evidence. The integrated workflow supplies evidence about composition and actual behavior.
4. **Describe adoption in terms of requirements.** Report which requirements are met, which remain unmet, and why any obligations are inapplicable. Use a scoped conformance claim when the evidence supports every applicable obligation.

## Steps

Work through the [general checklist](general-checklist.md). It sends you to [this pillar’s steps](checklist.md) once the files are installed.
