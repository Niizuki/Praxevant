# Prism Project Editor (.NET 10 / Blazor + Roslyn vertical slice)

This runnable sample implements the [Project editor example](../../examples/project-editor.md) to verify [Prism’s](../../specification/README.md) boundaries in real .NET 10 code. Historical `Tsui.*` C# namespaces/identifiers and diagnostic IDs (`TSUI003`, `TSUI005`, `TSUI013`) are kept intact in the runnable sample code.

## Project layout and Prism boundaries

| Project | Logical area | Requirements demonstrated |
| --- | --- | --- |
| `src/Tsui.Contracts` | Service & navigation contracts | `PRISM-SEMANTIC-CONTRACTS`, `PRISM-OPERATIONS`, `PRISM-TRANSPORT` (`ProjectId`, `NonEmptyText`, `DiagnosticReference`, `IProjectService`), `PRISM-NAVIGATION` (`AppRoute`, `NavigationParseResult`, `NavigationRouteCodec`) |
| `src/Tsui.Presentation` | Presentation logic | `PRISM-BOUNDARIES`, `PRISM-A11Y-USE`, `PRISM-EXPLICIT-STATE`, `PRISM-INTERACTIONS` (`ProjectEditorPresenter`, draft retention, superseded revisions, late results, semantic `ProjectFocusTarget`, zero UI/HTTP/router refs) |
| `src/Tsui.UiSystem` | UI system & design foundation | `PRISM-PRIMITIVES`, `PRISM-VARIANTS`, `PRISM-LAYOUT`, `PRISM-A11Y-CONTRACTS`, `PRISM-INTERACTIONS` (`ButtonContent` union, `SplitFraction` `[0.2, 0.8]`, `TsuiFocusHost` at-most-once focus, `TsuiDialog` focus entry, containment and return for the confirmation and unsaved-changes dialogs, `tsui-foundation.css`) |
| `src/Tsui.Composition` | Application composition | `PRISM-PRIMITIVES`, `PRISM-NO-LOCAL-STYLE`, `PRISM-COMPOSITION` (`ProjectEditorPage.razor` composed strictly from `Tsui.*` primitives; zero HTML tags, `style`/`class` attributes, or `.css` files) |
| `src/Tsui.Analyzers` | Automated boundary enforcement | `PRISM-ENFORCEMENT` (`TSUI003` bans raw elements and HTML passed to `AddMarkupContent` or, as a `MarkupString`, to `AddContent` in composition; `TSUI005` bans `style`/`class`/dynamic attributes/`@attributes` + MSBuild stylesheet check; `TSUI013` bans `System.Net.Http` and `Microsoft.AspNetCore.Components` in presentation) |
| `src/Tsui.App` | Transport & router adapters | `PRISM-BOUNDARIES`, `PRISM-TRANSPORT` (`InProcessProjectService`), `PRISM-NAVIGATION` (`BlazorNavigationAdapter`, `NavigationLock` unsaved-changes guard) |
| `tests/Tsui.ProjectEditor.Tests` | Verification suite | `PRISM-ENFORCEMENT` (xUnit contract/presenter tests, bUnit UI/focus/composition tests, in-memory Roslyn analyzer tests) |

## Running tests and the app

Run all unit, bUnit, and Roslyn analyzer tests (84 passing tests covering Prism’s boundaries):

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

## Dialog focus (PRISM-INTERACTIONS)

`TsuiDialog` holds the mechanics that both dialogs share, together with `TsuiFocusHost`:

- **Entry**: focus moves to the least destructive action, **Cancel** or **Stay and keep editing**.
- **Containment**: the host marks everything outside its `Dialogs` slot `inert`, so the browser itself keeps focus, clicks and assistive technology out. A focus request that arrives meanwhile waits until the dialog closes.
- **Dismissal and return**: Escape gives the same outcome as the least destructive action. Focus then goes to the control that composition names in `ReturnFocusKey`, unless presentation requested another target. After **Confirm delete** it requests the name field, because the delete button is unavailable by then.

[DialogFocusTests](tests/Tsui.ProjectEditor.Tests/DialogFocusTests.cs) proves which element the UI system asks the browser to focus, when it asks, and that the page behind is marked `inert`. It runs without a browser. By hand, in a Chromium browser on 2026-12-23, the delete dialog took focus, kept Tab and Shift+Tab inside, closed on Escape also after a click on the backdrop, which is focusable for that purpose, and returned focus to **Delete project**; deleting a project with unsaved text asked no further question. Repeat that check after changing the dialogs. Focus can still leave the page for the browser's own controls, as with a native modal dialog. Whether a screen reader announces the dialog's title and text has not been checked.

A button whose action is running uses `InProgress` instead of `Disabled`: it ignores clicks but keeps focus, which a browser takes from a disabled control. **Save** does this.

Containment covers only what the host wraps. Content rendered outside `TsuiFocusHost` stays reachable. `App.razor` renders none.

## Late results (PRISM-EXPLICIT-STATE)

[PresenterLateResultTests](tests/Tsui.ProjectEditor.Tests/PresenterLateResultTests.cs) pins what a result does when it arrives after the user moved on or kept typing:

- A delete result belongs to its own project. If another project is open, that project keeps its state, draft and focus, and the result shows when the user opens the original project again. An unresolved delete keeps blocking a second one there.
- A failed save changes nothing for a project opened since. The user already chose to discard that draft, so the failure is not reported.
- A completed save updates the project's record. Text typed during the save stays as an unsaved draft, a newer remote record stays current, and a project deleted meanwhile does not come back.

## Semantic analyzer scope (PRISM-ENFORCEMENT)

`TsuiBoundaryAnalyzer` operates on Roslyn's semantic model rather than raw text scanning:

- **Only marked assemblies**: the analyzer checks an assembly that declares its area with `[assembly: TsuiLogicalArea(...)]`, or with `AssemblyMetadata("TsuiLogicalArea", ...)`, as `Composition` or `Presentation`. It skips an assembly without the attribute silently, with no diagnostic. A new composition or presentation project is unchecked until it declares its area and references the analyzer.
- **Composition (`IOperation`, `OperationKind.Invocation`)**: inspects every invocation resolving to `RenderTreeBuilder.OpenElement`, `AddMarkupContent`, `AddContent` with a `MarkupString`, `AddAttribute`, `AddComponentParameter`, or `AddMultipleAttributes`. Because analysis uses resolved `IOperation` invocations and constant evaluation, it covers null-conditional calls (`builder?.OpenElement(...)`), casts (`((RenderTreeBuilder)builder).AddAttribute(...)`), values returned from methods (`AddMarkupContent(..., GetMarkup())`, `AddAttribute(..., GetAttrName(), ...)`), interpolated markup (`$"<span>{label}</span>"`), and dynamic attribute/parameter names (`<dynamic attribute>`).
- **Presentation (`SemanticModel.GetSymbolInfo`)**: checks type-referencing `IdentifierName` and `GenericName` nodes against forbidden namespaces (`System.Net.Http` and `Microsoft.AspNetCore.Components`).
- **False-positive controls**: [AnalyzerTests](tests/Tsui.ProjectEditor.Tests/AnalyzerTests.cs) verifies that resembling constructs (`nameof(style)`, interpolation format specifiers such as `$"{amount:0.00} class style"`, `string.Format("{0:style}", amount)`, approved component parameters, and plain constant text in `AddMarkupContent`) trigger zero diagnostics.
- **Razor coalescing lesson**: Blazor's Razor compiler coalesces static HTML without `@` expressions (such as `<button>Raw</button>`) into `RenderTreeBuilder.AddMarkupContent(...)` instead of `OpenElement(...)`. Inspecting `AddMarkupContent` alongside `OpenElement` caught this bypass during intentional mutation testing. An explicit `@((MarkupString)"<button>")` takes a third path, `AddContent(..., MarkupString)`, which is inspected for the same reason.
