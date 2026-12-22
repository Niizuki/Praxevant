# Keystone

![Keystone](../../identity/keystone.svg)

**Micro-Engine Architecture** is a Praxevant [**Engineering Pillar**](../../specification.md#two-sets). It defines durable capability boundaries for applications and libraries. It can be adopted independently.

## Foundational · Capability boundaries

- **KEYSTONE-ENGINE** Give each engine a coherent responsibility, explicit inputs and outputs, a discoverable contract, accountable ownership and independent verification. An engine can run in-process. Use separate deployment only where delivery, isolation or operations justify it. Before creating an engine or adding to its public contract, write that contract first: the observable capability, the failure behavior and the evidence each requires. Then expose the smallest surface that satisfies it.
- **KEYSTONE-DEPENDENCY** Dependencies should follow responsibility. Foundations supply genuinely shared primitives. Utility libraries and foundations follow the same discipline of explicit contracts and tests even when they are not engines.
- **KEYSTONE-PUBLIC-CONTRACT** Allow a component to depend on another engine’s public contract where the responsibility naturally requires it. Cross-domain access to concrete implementation or reuse of another engine’s specialized business logic warrants investigation. Check cycles and callers that routinely bypass public contracts, including through internal-visibility grants or reflection. A guard over package or project references alone does not see cycles or bypasses inside one project. Extract shared capability, create an explicit integration engine or reconsider ownership.
- **KEYSTONE-BUILD-OR-ADOPT** A project can build a capability, adopt a suitable library’s public contract directly, or adapt one or more libraries into an engine. Prefer an established implementation where it fits, weighing maintenance, licensing, security, compatibility, API quality, transitive dependencies and ownership cost (follow [Foundation’s selection and consultation flow](../foundation/technology-selection.md) to approve new dependencies). An adapter earns its place by expressing policy, translating failures, managing lifecycle or sharing integration; a one-for-one copy of the vendor API adds a second contract to maintain.
- **KEYSTONE-VERIFY** Validate engine boundaries and failure behavior with focused tests plus consumer integration tests. Keep results and errors stable at public boundaries. Reuse shared seams proportionately.

## Opinionated · Packaging and strong types

- **KEYSTONE-PACKAGING** Use native packaging where it makes boundaries enforceable and consumption practical. Choose cohesive repositories that can contain multiple engines and packages. Extract a standalone repository when ownership, release or visibility materially differs. A UI repository and an infrastructure repository can each release several independently consumable packages. A shared foundation package may group small primitives. Keep business-specific logic with its owner. A tiny authentication package can still be worthwhile when it belongs to a coherent family and consumers need it separately.
- **KEYSTONE-EXTRACTION** Assess extraction continuously. Two independent consumers are strong evidence. A single consumer can justify extraction through clear ownership, a valuable contract or likely reuse. Reassess consolidation as well. If a separate package always changes with its only consumer, or two abstractions duplicate the same responsibility, compare the cost of retaining the boundary with merging it. Similar-looking code with different business meaning is weak evidence for sharing.
- **KEYSTONE-VERSIONS** Manage dependency versions centrally (such as through workspace catalogs, Central Package Management or a single version manifest) within a coherent build. Justify divergent versions, including SDK and tool versions set elsewhere and overrides that roll forward to newer versions. Preserve each published package’s consumer dependency contract, and introduce abstraction packages when callers need an independent contract.
- **KEYSTONE-TYPES** Prefer strongly typed identifiers, quantities and values where they prevent meaningful misuse. Prefer explicit state models that prevent invalid combinations. Put universal primitives in foundation code and domain-specific identities with their owner. Separate deserialization or transport representation from in-process intent. A bare primitive belongs at the seams: parsing, serialization and external systems. Elsewhere it needs a stated reason, such as a genuinely polymorphic or throwaway handle. Migrate an existing primitive one whole identity space at a time, through every layer that carries it, never in one layer only.
- **KEYSTONE-PRESTABLE** Establish an explicit pre-stable period for packages. In `0.x.y`, use `x` for breaking contract changes and `y` for compatible changes, including fixes. At `1.0.0`, make compatibility expectations explicit and use ordinary semantic versioning. Production use and contract maturity can progress separately. About six months is a suggested minimum maturation period. Roughly two months without significant architectural or breaking changes is a useful signal. Neither automatically triggers graduation. Judge the package on real use, known churn and consumer obligations. For committed consumers, communicate deprecation and migration, verify the transition and retire compatibility code when obligations permit. See [preservation and retirement](../foundation/technology-selection.md#transitions-and-preservation).

## Component configuration

**Foundational when an engine accepts configuration.**

**KEYSTONE-CONFIG** An engine declares and validates its configuration contract independently. Supply safe intrinsic defaults, identify required inputs that lack a safe default and accept application overrides through the public contract. The host chooses sources and environments. A reusable engine should work when its caller supplies valid options directly.

An engine may ship a copy-and-paste integration template. Identify required, optional and defaulted values, use placeholders for secrets and verify the example against the contract. Remove explanatory comments and unused sections during integration. The template helps a consumer get started and has no runtime precedence. See the [host configuration lifecycle](../foundation/configuration.md).

## Advocated · Development attachment and agent-facing tools

- **KEYSTONE-ATTACHMENT** Allow a consumer to opt in locally to joint compilation against a neighboring package checkout while keeping normal package references as the default. Jointly compile and run a consumer test, support integrated debugging where practical, then detach and verify against the published package in a clean environment. Keep overrides machine-local and fail merges, releases or publishes if local path overrides remain active (exercised by positive and negative tests).
- **KEYSTONE-AGENT-TOOLS · Foundational when exposing operations to agents.** When exposing application capabilities for external agents via a protocol (such as UTCP or MCP) or a documented CLI/API, publish accurate inputs, outputs, failures, side effects and authorization constraints, verifying observed success, invalid input and denied access through the real boundary. Enforce identical authentication, authorization, validation, redaction and audit controls as human callers, and keep domain contracts protocol-independent.

## Recommended · Agent-native applications

Where justified, design capabilities for external agents as first-class consumers alongside UI and traditional integrations: structured discovery, clear health diagnostics, controlled actions, recovery and authority-bounded handoffs. The broader design stays optional even when exposing individual operations.

## Composition

See [strongly typed artifacts](artifacts.md) for external payloads, [the capability boundary walkthrough](examples/capability-boundaries.md) for engine sizing and ID migration examples, and [Folio](../folio/README.md) for discoverable organization. [Adopting this pillar](adopt/README.md). Conformance evidence consists of a boundary map, representative contracts, dependency checks and consumer tests. Report attachment and agent-tool policy where applicable.

Licence: part of Praxevant, under [CC0 1.0 or MIT](../../README.md#licence).
