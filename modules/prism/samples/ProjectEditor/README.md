# Prism Project Editor (.NET 10 / Blazor + Roslyn vertical slice)

This runnable sample implements the [Project editor example](../../examples/project-editor.md) to verify [Prism v0.2 draft](../../specification/README.md) boundaries in real .NET 10 code. Historical `Tsui.*` C# namespaces/identifiers and diagnostic IDs (`TSUI003`, `TSUI005`, `TSUI013`) are kept intact in the runnable sample code.

## Project layout and Prism boundaries

| Project | Logical area | Requirements demonstrated |
| --- | --- | --- |
| `src/Tsui.Contracts` | Service & navigation contracts | `PRISM-SEMANTIC-CONTRACTS`, `PRISM-OPERATIONS`, `PRISM-TRANSPORT` (`ProjectId`, `NonEmptyText`, `DiagnosticReference`, `IProjectService`, `AppRoute`, `NavigationRouteCodec`) |
| `src/Tsui.Presentation` | Presentation logic | `PRISM-BOUNDARIES`, `PRISM-A11Y-USE`, `PRISM-EXPLICIT-STATE`, `PRISM-INTERACTIONS` (`ProjectEditorPresenter`, draft retention, superseded revisions, semantic `ProjectFocusTarget`, zero UI/HTTP/router refs) |
| `src/Tsui.UiSystem` | UI system & design foundation | `PRISM-PRIMITIVES`, `PRISM-VARIANTS`, `PRISM-LAYOUT`, `PRISM-A11Y-CONTRACTS`, `PRISM-INTERACTIONS` (`ButtonContent` union, `SplitFraction` `[0.2, 0.8]`, `TsuiFocusHost` at-most-once focus, accessible confirmation/unsaved dialogs, `tsui-foundation.css`) |
| `src/Tsui.Composition` | Application composition | `PRISM-PRIMITIVES`, `PRISM-NO-LOCAL-STYLE`, `PRISM-COMPOSITION` (`ProjectEditorPage.razor` composed strictly from `Tsui.*` primitives; zero HTML tags, `style`/`class` attributes, or `.css` files) |
| `src/Tsui.Analyzers` | Automated boundary enforcement | `PRISM-ENFORCEMENT` (`TSUI003` bans raw elements/`AddMarkupContent` HTML in composition; `TSUI005` bans `style`/`class`/dynamic attributes/`@attributes` + MSBuild stylesheet check; `TSUI013` bans `System.Net.Http` and `Microsoft.AspNetCore.Components` in presentation) |
| `src/Tsui.App` | Transport & router adapters | `PRISM-BOUNDARIES`, `PRISM-TRANSPORT` (`InProcessProjectService`, `BlazorNavigationAdapter`, `NavigationLock` unsaved-changes guard) |
| `tests/Tsui.ProjectEditor.Tests` | Verification suite | `PRISM-ENFORCEMENT` (xUnit contract/presenter tests, bUnit UI/focus/composition tests, in-memory Roslyn analyzer tests) |

## Running tests and the app

Run all unit, bUnit, and Roslyn analyzer tests (42 passing tests covering v0.2 draft boundaries):

```powershell
dotnet test modules/prism/samples/ProjectEditor/Tsui.ProjectEditor.sln
```

Run the interactive Blazor Web App:

```powershell
dotnet run --project modules/prism/samples/ProjectEditor/src/Tsui.App
```

Inside the running app:
- Selecting **Timeout Recovery Demo** and confirming deletion triggers `UnknownCompletion` with opaque support reference `SIM-408-DEMO`, disabling duplicate delete until you click **Check delete status**.
- Navigating to an invalid URL such as `/projects/missing` triggers the `InvalidRoute` recovery view.
- Navigating away or using the browser Back button with unsaved edits triggers the shared `UnsavedChanges` interaction.

## Semantic analyzer scope (PRISM-ENFORCEMENT)

`TsuiBoundaryAnalyzer` operates on Roslyn's semantic model rather than raw text scanning:

- **Composition (`IOperation`, `OperationKind.Invocation`)**: inspects every invocation resolving to `RenderTreeBuilder.OpenElement`, `AddMarkupContent`, `AddAttribute`, `AddComponentParameter`, or `AddMultipleAttributes`. Because analysis uses resolved `IOperation` invocations and constant evaluation, it covers null-conditional calls (`builder?.OpenElement(...)`), casts (`((RenderTreeBuilder)builder).AddAttribute(...)`), values returned from methods (`AddMarkupContent(..., GetMarkup())`, `AddAttribute(..., GetAttrName(), ...)`), interpolated markup (`$"<span>{label}</span>"`), and dynamic attribute/parameter names (`<dynamic attribute>`).
- **Presentation (`SemanticModel.GetSymbolInfo`)**: checks type-referencing `IdentifierName` and `GenericName` nodes against forbidden namespaces (`System.Net.Http` and `Microsoft.AspNetCore.Components`).
- **False-positive controls**: [AnalyzerTests](tests/Tsui.ProjectEditor.Tests/AnalyzerTests.cs) verifies that resembling constructs (`nameof(style)`, interpolation format specifiers such as `$"{amount:0.00} class style"`, `string.Format("{0:style}", amount)`, approved component parameters, and plain constant text in `AddMarkupContent`) trigger zero diagnostics.
- **Razor coalescing lesson**: Blazor's Razor compiler coalesces static HTML without `@` expressions (such as `<button>Raw</button>`) into `RenderTreeBuilder.AddMarkupContent(...)` instead of `OpenElement(...)`. Inspecting `AddMarkupContent` alongside `OpenElement` caught this bypass during intentional mutation testing.
