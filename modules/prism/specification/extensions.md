# Extensions and specialized rendering

**Prism v0.2 draft** · [Specification index](README.md)

## 9. Extensions and specialized rendering

| Need | Architectural route |
| --- | --- |
| Arrange existing elements | Compose approved elements directly. |
| Express a domain concept or workflow | Define an application-owned domain composite. |
| Add a reusable primitive, variant, or interaction | Extend the UI system and publish the contract. |
| Render task-specific geometry or interaction | Approve a specialized surface and contain rendering and platform dependencies within it. |

**PRISM-EXTENSIONS — Bounded extensions.** The UI system MUST govern the extension boundary. Each specialized surface MUST have a declared owner, purpose, scope, lifecycle status (such as active, candidate for promotion, or deprecated), and typed public inputs and outputs. Its approval MUST record why standard composition is insufficient and how applicable accessibility and interaction guarantees are met. Direct platform rendering, arbitrary geometry, and other lower-level mechanisms MAY be used inside the boundary for its declared purpose. The boundary MUST contain those mechanisms and MUST NOT provide a general-purpose route around the UI system. Surrounding application UI MUST continue to use approved primitives and interaction patterns. The surface MUST preserve access to that UI, including applicable navigation, focus entry and exit, and access to surrounding controls.

**Recommendation.** Treat reaching for a specialized surface to work around ordinary layout or styling limits as a boundary smell rather than normal extension. Legitimate specialized surfaces solve domain geometry, rendering, or interaction problems that standard composition cannot express; reusing one approved surface across multiple workflows within its declared scope is healthy reuse. Record an optional review trigger where helpful, and when teams repeatedly build similar bespoke patterns—or multiple consumers need a reusable slice of a specialized surface—promote that capability into the shared UI system as a published primitive or pattern.

**Example.** A node editor can render nodes and connectors at coordinates stored in the graph and support panning, zooming, and an accessible path for selection and connection. Its toolbar, menus, and dialogs use the shared vocabulary. The editor's coordinates are domain data. They do not determine the size or appearance of unrelated buttons.
