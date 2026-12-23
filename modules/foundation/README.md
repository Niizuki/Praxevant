# Foundation

![Foundation](../../identity/foundation.svg)

**Engineering Infrastructure** is a Praxevant [**Engineering Pillar**](../../specification.md#two-sets). It defines repeatable development, operability, security, configuration and infrastructure decisions. A project can adopt it independently and scale the mechanisms to its needs.

**Production** in these rules means whatever reaches users: a deployed service, a published release or a shipped client build. A project that ships nothing yet still keeps development aids, test data and shortcuts away from users. It records when each production check will be added, such as with the first release build, and adds it then.

## Foundational · Reproducible operation

- **FOUNDATION-REPRODUCE** Make dependency acquisition, configuration, local run, build, verification and distribution discoverable and reproducible. Provide meaningful environment setup and startup errors. Verify readiness, failure paths and recovery through normal entry points. A feature ships in the same change with the idempotent fixtures or seed data that demonstrate it, so a fresh clone can show it and its tests keep up with the features.
- **FOUNDATION-OPERATE** Give developers durable first-class operating workflows. They are the first consumers. Support debugging, representative workflows, health, diagnostics, usable logs and ways to reproduce failures. Separate development, test and production authorization and data. Before anything ships, a test still gets its own data, such as its own user folder, rather than a developer’s or user’s.
- **FOUNDATION-ROBUST** Treat logging, security and failure design as common engineering responsibilities. Use structured contextual logs with correlation, meaningful classification, redaction and accessible diagnosis. Select metrics and tracing where they answer operational questions. Handle partial failure, retries, cancellation and concurrency with appropriate integrity and recovery semantics.
- **FOUNDATION-TRUST** Identify trust boundaries, enforce least privilege, protect secrets and validate both inputs and authorization. Keep development identity and temporary credentials out of production operation. Local shortcuts require explicit activation, must default off and must be visibly identified when active. Production startup must reject known insecure settings. Automate checks that shortcuts default off, only work in isolated local development and fail closed for production or an unverified deployment, even if an editable environment label changes.
- **FOUNDATION-REFUSE** Refuse unrecognized inputs, permissions, operations, formats, versions and out-of-range values before modifying state, naming clearly what was refused. Establish identity and authority solely from verified credentials or verified system state — never from request claims, delivery, possession or look-alike structure. Test both acceptance and refusal paths so guards cannot fail open unseen; verify active-state flags have enforcing code, not just headers or docs. (User preferences are repaired rather than refused per [FOUNDATION-CONFIG-BIND](configuration.md#foundational--one-configuration-authority).)
- **FOUNDATION-TEST-DATA** Use invented data in tests, fixtures and examples. Keep real personal data, recordings of real use and production credentials out of the repository.
- **FOUNDATION-ERRORS** Express expected domain failures as typed results (such as discriminated unions) so callers handle failures explicitly. Propagate stable outcomes, contextualize at integration boundaries, translate at external seams, preserve cancellation and safe diagnostics, and never swallow exceptions, double-log, leak vendor exceptions or wrap crashes in broad catch-all handlers so failures pass as ordinary refusals.

## Opinionated · Development fidelity and console

- **FOUNDATION-CONSOLE.** A development console may include command or API execution, log search, diagnostics, state inspection, a UI playground, reproductions and redacted effective configuration. Let a developer run a real operation and follow its correlated log entries with level or engine filters. Reuse typed UI components. A standalone Foundation adopter can use a native toolkit. When composing with Prism, apply its [visual vocabulary](../prism/specification/visual-system.md). Exclude developer-only functionality from production artifacts where practical, otherwise enforce explicit environment and access controls.
- **FOUNDATION-DEV-IDENTITY.** Prefer generated local credentials where feasible, realistic development identities and role switching through the normal authorization model. Temporary credentials or a deliberate authentication bypass may be provided for explicitly isolated early development. Prevent them from entering production operation with independent deployment and verification controls. Keep shared environments faithful to production authentication and authorization. Apply the same fidelity principle to storage, failure simulation, external service substitutes and controllable clocks.
- **FOUNDATION-RECOVERY.** For major failure modes, verify observable faults, the recovery workflow and safe operator feedback. Do not rely on manual log scraping when routine diagnosis needs a more direct path.

## Opinionated · Strict builds

- **FOUNDATION-WARNINGS.** Treat compiler, analyzer, linter and dependency-audit warnings as errors identically locally and in CI from project start (or baseline legacy warnings in existing code, block new ones and shrink the baseline incrementally). Suppress individual warnings only by code at minimal scope with an adjacent rationale, prove warnings-as-errors with a deliberate warning test, and fix newly surfaced dependency-audit failures in their own change.
- **FOUNDATION-PIPELINE.** Set check execution location with the owner (local script, self-hosted runners or hosted CI), keeping to that recorded dated choice until reopened. Recommend the smallest option meeting merge, platform and release needs, keeping CI aligned with local commands and running it on changes rather than schedules. Before recommending hosted CI, check repo visibility, plan terms, runner types and budget limits — noting that private hosted runs consume billing-owner quota — and record the choice and reopening triggers without inventing quota numbers.

## Advocated and recommended capabilities

**Advocated.** Add simple diagnostics or scenario panels for engines where they improve engine adoption and testing. Share the development UI shell. A serialization round trip, a template preview or an interactive component gallery can exercise the public contract independently. Retain automated verification alongside exploration.

For unattended or operationally important services, actively assess whether material incidents warrant developer or operator notification.

**Recommended.** Offer opted-in, policy-controlled notifications for material incidents through an adapter where useful. Authorize recipients, rate-limit and deduplicate alerts, and isolate delivery failure from the application operation. Share only redacted operational context through the chosen channel.

## Conformance

Use the normal local run and release paths. Show a supported environment selection, safe failed startup or configuration load, one expected operation failure, a traceable log event, and a production guard where a development shortcut exists. Describe applicability, evidence and deviations. [Adopting this pillar](adopt/README.md) · [Configuration](configuration.md) · [Technology selection and lifecycle](technology-selection.md).

Licence: part of Praxevant, under [CC0 1.0 or MIT](../../README.md#licence).
