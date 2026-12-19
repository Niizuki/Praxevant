# Prism v0.2 specification

**Open architecture specification · Draft v0.2 · For review**

Read these six documents together. They describe the requirements for a conforming Prism application, regardless of programming language, rendering framework, or visual identity. The section numbers and requirement IDs are shared across the documents.

| Sections | Specification |
| --- | --- |
| §§1–3 | [Principles and terminology](principles.md) gives the manifesto, scope, definitions, and logical boundaries. |
| §§4–5 | [Visual vocabulary and layout](visual-system.md) covers exclusive primitive ownership, semantic choices, tokens, composition, and adaptive layout. |
| §§6–7 | [Presentation and accessibility](presentation.md) covers accessible behavior, explicit state, and shared interactions. |
| §8 | [Service and API contracts](service-contracts.md) covers typed operations and transport independence. |
| §9 | [Extensions and specialized rendering](extensions.md) defines controlled extension boundaries. |
| §10 | [Conformance](conformance.md) defines the claims, automated checks, and evidence expected of implementations, and the development frontend that a project without a user interface adds. |

Interpret the requirement keywords using the [scope and terminology](principles.md#2-scope-and-terminology). The separate [examples](../README.md#examples-and-adoption), [adoption guide](../adopt/README.md), and [review notes](../docs/v0.1-review.md) are informative.

## Versioning and requirement identifiers

Requirement identifiers (`PRISM-*`) are stable and MUST NOT be reused for different obligations if a requirement is ever retired. Draft releases (`v0.x`) may refine requirements before `v1.0`. Each version names one text: a change to a requirement is published under a new version, never added to a version already published, so that an adoption record or claim can name the text it used. From `v1.0` onward, specification releases follow semantic versioning: major releases for breaking conformance changes, minor releases for backward-compatible additions or optional platform profiles, and patch releases for clarifications.
