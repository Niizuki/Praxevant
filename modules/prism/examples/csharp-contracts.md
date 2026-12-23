# C# contract patterns

This example illustrates how an application in modern C# (.NET) can express Prism's boundary guarantees without coupling presentation logic to a rendering framework or backend transport. Names and component tags are illustrative.

## 1. Semantic focus and interaction handoff

Under [PRISM-BOUNDARIES](../specification/principles.md#3-semantic-intent-and-logical-boundaries), [PRISM-A11Y-USE](../specification/presentation.md#6-accessibility), and [PRISM-INTERACTIONS](../specification/presentation.md#7-presentation-state-and-interactions), presentation logic does not hold UI element references or drive platform focus directly. Instead, it emits semantic focus targets paired with a monotonic sequence number and explicit interaction state.

```csharp
public readonly record struct ProjectId(string Value);

public enum ProjectFieldId { Name, DueDate }

public abstract record ProjectFocusTarget
{
    private ProjectFocusTarget() { }

    public sealed record Field(ProjectFieldId Id) : ProjectFocusTarget;
    public sealed record ListItem(ProjectId Id) : ProjectFocusTarget;
    public sealed record ListHeader : ProjectFocusTarget;
    public sealed record DeleteAction : ProjectFocusTarget;
}

public sealed record FocusRequest<TTarget>(long Sequence, TTarget Target);

public sealed record PendingDeleteConfirmation(
    ProjectId ProjectId,
    string ProjectName,
    bool HasUnsavedChanges);

public sealed record ProjectEditorState(
    ProjectId ActiveId,
    string DraftName,
    string DraftDueDate, // PRISM-SEMANTIC-CONTRACTS: preserves incomplete input as draft data
    FocusRequest<ProjectFocusTarget>? FocusRequest,
    PendingDeleteConfirmation? PendingConfirmation);
```

When a save operation returns a name conflict or a remote update deletes the active project, presentation updates state purely in domain terms:

```csharp
// Conflict on save: direct focus to the conflicting field without touching DOM/UI handles
state = state with
{
    FocusRequest = new(nextSeq++, new ProjectFocusTarget.Field(ProjectFieldId.Name))
};

// Remote deletion of ActiveId: recover focus to a meaningful surviving target (PRISM-A11Y-USE)
ProjectFocusTarget fallback = survivingNeighborId is { } id
    ? new ProjectFocusTarget.ListItem(id)
    : new ProjectFocusTarget.ListHeader();

state = state with { FocusRequest = new(nextSeq++, fallback) };
```

Application composition binds those semantic requests to UI-system contracts:

```xml
<TsuiFocusHost TTarget="ProjectFocusTarget" Request="Presenter.State.FocusRequest">
    <ChildContent>
        <TsuiTextField Label="Project name"
                       Value="Presenter.State.DraftName"
                       FocusKey="new ProjectFocusTarget.Field(ProjectFieldId.Name)"
                       OnValueChanged="Presenter.UpdateName" />
        <TsuiButton Label="Delete project"
                    FocusKey="new ProjectFocusTarget.DeleteAction()"
                    OnClick="Presenter.RequestDelete" />
    </ChildContent>
    <Dialogs>
        <TsuiDestructiveConfirmation Pending="Presenter.State.PendingConfirmation"
                                     ReturnFocusKey="new ProjectFocusTarget.DeleteAction()"
                                     OnOutcome="Presenter.HandleDeleteConfirmation" />
    </Dialogs>
</TsuiFocusHost>
```

Inside the UI system, `TsuiFocusHost` enforces two behavioral invariants required by PRISM-INTERACTIONS:

1. **Sequence deduplication.** Focus is applied only when `Request.Sequence` advances, so routine re-renders (such as typing in a field) never yank focus back.
2. **Deferred mount handling.** If the target anchor mounts on the next render pass (for example, returning to a list header), `TsuiFocusHost` retains the pending `Sequence` until that `FocusKey` registers or a newer `Sequence` supersedes it.

The dialogs own focus entry and Escape dismissal. `TsuiFocusHost` makes the page behind an open dialog inert and returns focus to the control named in `ReturnFocusKey`, unless presentation requested another target.

## 2. Navigation and deep links behind an adapter

Under [PRISM-SEMANTIC-CONTRACTS](../specification/principles.md#3-semantic-intent-and-logical-boundaries), [PRISM-INTERACTIONS](../specification/presentation.md#7-presentation-state-and-interactions), and [PRISM-NAVIGATION](../specification/service-contracts.md#8-service-and-api-contracts), raw URLs, query strings, and router APIs belong behind an adapter boundary. Presentation works only with typed destinations and explicit parse outcomes.

```csharp
public enum EditorSection { Overview, Settings }

public abstract record AppRoute
{
    private AppRoute() { }

    public sealed record ProjectList : AppRoute;
    public sealed record ProjectDetail(ProjectId Id, EditorSection Section = EditorSection.Overview) : AppRoute;
}

public abstract record NavigationParseResult
{
    private NavigationParseResult() { }

    public sealed record Matched(AppRoute Route) : NavigationParseResult;
    public sealed record InvalidRoute(string RawLocation) : NavigationParseResult;
}

public interface INavigationAdapter
{
    NavigationParseResult Parse(string rawLocation);
    string Format(AppRoute route);
    ValueTask<bool> TryNavigateAsync(AppRoute destination, bool hasUnsavedChanges, CancellationToken ct);
}
```

When `hasUnsavedChanges` is `true`, the navigation adapter intercepts route transitions (including browser back navigation) and delegates the decision to presentation's shared `UnsavedChanges` interaction before committing the platform location change.

## 3. Opaque diagnostic references on service outcomes

Under [PRISM-OPERATIONS](../specification/service-contracts.md#8-service-and-api-contracts) and [PRISM-TRANSPORT](../specification/service-contracts.md#8-service-and-api-contracts), presentation must not inspect HTTP status codes or wire errors, yet users often need a support reference when an operation fails or completes with uncertainty. An opaque value type bridges both needs cleanly:

```csharp
public readonly record struct DiagnosticReference(string Value);

public abstract record ProjectDeleteOutcome
{
    private ProjectDeleteOutcome() { }

    public sealed record Deleted(ProjectId Id) : ProjectDeleteOutcome;
    public sealed record Forbidden : ProjectDeleteOutcome;
    public sealed record UnknownCompletion(DiagnosticReference? Reference) : ProjectDeleteOutcome;
    public sealed record ServiceUnavailable(DiagnosticReference? Reference) : ProjectDeleteOutcome;
}
```

Presentation can display `Reference.Value` or wire it to a "Copy reference" action for support, while workflow decisions switch strictly on the closed `ProjectDeleteOutcome` hierarchy.

## 4. Constrained non-orthogonal variants and ambient style boundaries

Under [PRISM-VARIANTS](../specification/visual-system.md#4-controlled-visual-vocabulary), [PRISM-NO-LOCAL-STYLE](../specification/visual-system.md#4-controlled-visual-vocabulary), [PRISM-A11Y-CONTRACTS](../specification/presentation.md#6-accessibility), and [PRISM-ENFORCEMENT](../specification/conformance.md#10-conformance), three complementary techniques keep C# component APIs ergonomic while preserving strict guarantees:

1. **Split components when slots or semantics diverge.** Exposing `MediaCard` separately from `ContentBox`, or `SidebarPane` from `DetailPane`, eliminates invalid option combinations before writing a single constraint rule.
2. **Use closed unions for mutually exclusive shapes.** An icon-only action makes omitting its accessible label a compile-time error:

```csharp
public enum IconRole { Delete, Edit, Close }

public sealed record NonEmptyText
{
    public string Value { get; }
    private NonEmptyText(string value) => Value = value;

    public static bool TryCreate(string? value, out NonEmptyText? result)
    {
        if (string.IsNullOrWhiteSpace(value))
        {
            result = null;
            return false;
        }

        result = new NonEmptyText(value.Trim());
        return true;
    }
}

public abstract record ButtonContent
{
    private ButtonContent() { }

    public sealed record LabelOnly(NonEmptyText Text) : ButtonContent;
    public sealed record IconWithLabel(IconRole Icon, NonEmptyText Text) : ButtonContent;
    public sealed record IconOnly(IconRole Icon, NonEmptyText AccessibleLabel) : ButtonContent;
}
```

3. **Pair flat markup parameters with automated checks.** Where coupled parameter constraints would feel verbose as nested record constructors in markup, declarative constraint metadata enforced by a Roslyn analyzer (`[TsuiConstraint]` or variant-matrix rules) flags invalid combinations at build time. Alongside that analyzer, build checks enforce `PRISM-NO-LOCAL-STYLE` and `PRISM-ENFORCEMENT` by rejecting consumer `.css` / `.razor.css` files outside the design foundation and registered [§9](../specification/extensions.md#9-extensions-and-specialized-rendering) surfaces, as well as raw HTML elements or `style` / `class` attributes emitted by `RenderTreeBuilder` calls in application assemblies.
