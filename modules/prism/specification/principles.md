# Principles and terminology

**Prism v0.2 draft** · [Specification index](README.md)

Application developers express semantic intent. The UI system decides how to render it and how shared interactions behave. Presentation logic describes what the user can see and do through explicit state and interaction contracts. It communicates with services through typed requests and meaningful outcomes. Invalid, inconsistent, and unsupported choices should be unrepresentable wherever reasonably possible.

Prism defines architectural guarantees that independent implementations can satisfy. Each application or demonstrator can have its own UI library, vocabulary, themes, and visual identity. A touchscreen demonstrator and a dense desktop demonstrator can present the same destructive intent differently while preserving its meaning, accessibility, and interaction guarantees.

## 1. Manifesto

1. Intent over implementation.
2. Semantic contracts over arbitrary configuration.
3. Composition over local customization.
4. Correctness by construction over correctness by convention.
5. Explicit state over implicit assumptions.
6. Centralized behavior over duplicated behavior.
7. Controlled extensibility over unrestricted modification.
8. Transport independence over infrastructure coupling.
9. Automated enforcement over manual discipline.
10. Consistency without sacrificing expressiveness.

The manifesto states the design goals. The numbered requirements in [§§3–10](README.md) define conformance.

## 2. Scope and terminology

Prism applies to application-owned user interfaces, the presentation logic that drives them, and the service contracts they consume. It covers logical boundaries and observable guarantees. Programming language, UI and state-management frameworks, backend architecture, API transport, CQRS, and physical project or package structure remain implementation choices. The architecture leaves component names, token values, visual identity, and the shape of the presentation state model to each implementation.

**MUST** and **MUST NOT** indicate obligations and prohibitions. **SHOULD** indicates a recommendation whose trade-offs an implementation can weigh. **MAY** indicates permitted discretion. Examples, draft decisions, open questions, and possible future work are informative.

| Term | Meaning |
| --- | --- |
| Semantic intent | A purpose meaningful to the application or its users, such as a destructive action, a validation error, or fitting available space. |
| Typed contract | A named interface with a constrained set of values, shapes, or behaviors. Language types, schemas, and equivalent validated representations can express these constraints. |
| UI system and UI library | The UI system owns the application's visual and interaction vocabulary. The UI library exposes that vocabulary for application composition. The ownership boundary is logical and can span several modules. |
| Fundamental primitive | A reusable visual or interaction building block with its own rendering or baseline behavior, such as a button, input, dialog, text role, or stack. |
| Variant and token | A variant is a supported option of a component or pattern, such as a destructive intent or compact size. A token is a named design role resolved by the design foundation to a value for the active theme or platform. |
| Domain composite | An application-owned composition of approved elements that represents a domain concept or workflow, such as a project row with permitted actions. |
| Presentation state | The information and conditions that determine the current view, available actions, and relevant feedback. |
| Interaction contract | The inputs, events or outcomes, state transitions, and behavioral guarantees for a user interaction. |
| Service contract and transport adapter | The service contract describes operations or events in application terms. The adapter translates between that contract and an underlying protocol, wire format, routing mechanism, or in-process mechanism. |
| Specialized surface | A bounded, approved component that renders content with geometry, interaction, or performance needs beyond the standard composition vocabulary. |

## 3. Semantic intent and logical boundaries

**PRISM-SEMANTIC-CONTRACTS — Semantic contracts.** Application-facing choices for visuals, interactions, and service operations MUST express their meaning through typed contracts. Contracts MUST constrain invalid values and combinations by construction wherever validity is knowable at construction. Where validity depends on external input or runtime context, the owning boundary MUST check the value before admitting it as a valid choice and handle invalid or unknown values explicitly. The same rules apply to choices supplied by configuration, generated UI, and runtime inputs. A named wrapper counts as a constrained choice only if it enforces the applicable constraints. User content MAY include free-form values. Presentation MAY retain incomplete or invalid input as draft data, and MUST satisfy the receiving contract before submitting that data as an operation argument.

The architecture uses five logical areas. The table describes their responsibilities and the dependencies relevant to Prism.

| Logical area | Responsibility and permitted dependencies |
| --- | --- |
| Application composition | Arranges screens, workflows, and domain composites using the public UI vocabulary and presentation contracts. |
| UI system | Defines reusable primitives, layouts, and interaction patterns. Uses the design foundation to render them and exposes contracts for application content and callbacks. |
| Presentation logic | Owns application view state, action availability, navigation decisions, and the mapping of service outcomes to user-facing states. Uses semantic service contracts. |
| Design foundation | Resolves tokens and themes and implements rendering, accessibility, and platform integration for the UI system. |
| Service contracts | Describe typed operations, inputs, outcomes, and events. Transport adapters connect these contracts to infrastructure. |

**PRISM-BOUNDARIES — Boundary independence.** The UI system and design foundation MUST remain independent of application workflows and service transport details. Service contracts and transport adapters MUST remain independent of the UI vocabulary and theme. Application composition and presentation logic MUST use the published contracts at these boundaries. The application supplies domain content, state, and actions to reusable UI through its public interface. Contract names and types can be shared across logical areas while their responsibilities stay distinct.

**Several renderers.** When more than one renderer draws the same presentation state, such as an application client and a headless renderer used for diagnostics or tests, presentation logic decides each user-visible fact once and every renderer consumes it. A renderer that decides such a fact again from domain data duplicates presentation logic and can disagree with the others.
