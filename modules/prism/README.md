# Prism

![Prism](../../identity/prism.svg)

**Type-Safe UI Architecture** is a Praxevant [**Engineering Pillar**](../../specification.md#two-sets). It defines semantic contracts for visual systems, presentation state and services, and can be adopted independently.

**Specification draft v0.2 · For review**

Prism gives application developers a controlled vocabulary for expressing what the interface should do. The UI system owns how its primitives look and behave. Presentation logic models what the user can see and do, and services report outcomes in application terms.

For example, an editor requests a destructive action and supplies the project name. The desktop library can present a dialog and the touch library can present a sheet. The workflow consumes the same confirmation outcome and can distinguish a refused deletion from one whose completion is unknown. Each library can have its own visual identity.

## Specification

The [v0.2 specification](specification/README.md) contains the manifesto and all 18 requirements. Read it in order or start with the topic you need.

1. [Principles and terminology](specification/principles.md)
2. [Visual vocabulary and layout](specification/visual-system.md)
3. [Presentation and accessibility](specification/presentation.md)
4. [Service and API contracts](specification/service-contracts.md)
5. [Extensions and specialized rendering](specification/extensions.md)
6. [Conformance](specification/conformance.md)

## Examples and adoption

- [Visual vocabulary](examples/visual-vocabulary.md) covers component variants, box sizing, token resolution, and icon roles.
- [Project editor](examples/project-editor.md) follows the same task on desktop and touch and works through a [conformance claim](examples/project-editor.md#worked-conformance-claim).
- [Flow editor](examples/flow-editor.md) shows how a specialized rendering surface fits into the shared UI system.
- [C# contract patterns](examples/csharp-contracts.md) illustrates focus handoff, navigation adapters, opaque diagnostic references, and constrained component variants in C#.
- [Runnable .NET 10 / Blazor vertical slice](samples/ProjectEditor/README.md) implements the Project Editor with pure presentation logic, a Blazor UI system, Roslyn boundary analyzers, and xUnit/bUnit tests.
- [Adopting this pillar](adopt/README.md) guides adoption, workflow tracing, and assessment against the specification.

See the [v0.1 review decisions and open questions](docs/v0.1-review.md), Praxevant’s [change history](../../CHANGELOG.md), and [CC0 1.0 public domain dedication](LICENSE).

## Logical boundaries

The arrows show which areas use the contracts or capabilities of other areas. The organization of code and projects is an implementation choice.

```mermaid
flowchart LR
    Composition["Application composition"] --> UI["UI system"]
    Composition --> Presentation["Presentation logic"]
    UI --> Foundation["Design foundation"]
    Presentation --> Services["Service contracts"]
    Adapter["Transport adapter"] --> Services
```

[Read the logical responsibilities and requirements](specification/principles.md#3-semantic-intent-and-logical-boundaries).
