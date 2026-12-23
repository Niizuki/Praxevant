using Bunit;
using Microsoft.AspNetCore.Components;
using Microsoft.Extensions.DependencyInjection;
using Tsui.Composition;
using Tsui.Contracts;
using Tsui.Presentation;
using Tsui.UiSystem;
using Tsui.UiSystem.Components;
using Xunit;

namespace Tsui.ProjectEditor.Tests;

public sealed class UiSystemAndCompositionTests : BunitContext
{
    [Theory]
    [InlineData(0.19)]
    [InlineData(0.81)]
    [InlineData(double.NaN)]
    [InlineData(double.PositiveInfinity)]
    public void SplitFraction_RejectsOutOfBoundsValues(double raw)
    {
        Assert.False(SplitFraction.TryCreate(raw, out _));
    }

    [Theory]
    [InlineData(0.2)]
    [InlineData(0.5)]
    [InlineData(0.8)]
    public void SplitFraction_AcceptsFoundationBoundedValues(double raw)
    {
        Assert.True(SplitFraction.TryCreate(raw, out var fraction));
        Assert.Equal(raw, fraction.Value);
    }

    [Fact]
    public void TsuiButton_IconOnly_RendersAccessibleLabelAndHidesGlyph()
    {
        var cut = Render<TsuiButton>(p => p
            .Add(x => x.Content, new ButtonContent.IconOnly(IconRole.Delete, UiText.Create("Delete project")))
            .Add(x => x.Intent, ActionIntent.Destructive));

        var button = cut.Find("button");
        Assert.Equal("Delete project", button.GetAttribute("aria-label"));
        Assert.Equal("true", cut.Find("span").GetAttribute("aria-hidden"));
    }

    [Fact]
    public void TsuiButton_InProgress_IgnoresClicksWithoutBeingDisabled()
    {
        var clicks = 0;
        var cut = Render<TsuiButton>(p => p
            .Add(x => x.Content, new ButtonContent.LabelOnly(UiText.Create("Save")))
            .Add(x => x.InProgress, true)
            .Add(x => x.OnClick, () => clicks++));

        cut.Find("button").Click();

        Assert.Equal(0, clicks);
        Assert.False(cut.Find("button").HasAttribute("disabled"));

        cut.Render(p => p.Add(x => x.InProgress, false));
        cut.Find("button").Click();
        Assert.Equal(1, clicks);
    }

    [Fact]
    public void TsuiFocusHost_FocusesOncePerSequence_AndDoesNotRefocusOnRerender()
    {
        var driver = new RecordingFocusDriver();
        Services.AddSingleton<IFocusDriver>(driver);

        var cut = Render<TsuiFocusHost<string>>(p => p
            .Add(x => x.FocusSequence, 1L)
            .Add(x => x.FocusTarget, "name")
            .AddChildContent<TsuiTextField>(f => f
                .Add(x => x.Label, "Name")
                .Add(x => x.Value, "Alpha")
                .Add(x => x.FocusKey, "name")));

        Assert.Equal(1, driver.FocusCalls);

        // Re-render with the SAME sequence (simulating typing in another field) -> MUST NOT re-focus!
        cut.Render(p => p
            .Add(x => x.FocusSequence, 1L)
            .Add(x => x.FocusTarget, "name"));

        Assert.Equal(1, driver.FocusCalls);

        // Advance sequence to 2 even on same target -> MUST focus again
        cut.Render(p => p
            .Add(x => x.FocusSequence, 2L)
            .Add(x => x.FocusTarget, "name"));

        Assert.Equal(2, driver.FocusCalls);
    }

    [Fact]
    public void TsuiDestructiveConfirmation_HasDialogSemantics_AndHandlesCancelAndConfirm()
    {
        Services.AddSingleton<IFocusDriver>(new RecordingFocusDriver());
        UiConfirmationResult? outcome = null;
        var cut = Render<TsuiDestructiveConfirmation>(p => p
            .Add(x => x.IsOpen, true)
            .Add(x => x.Title, "Delete project?")
            .Add(x => x.TargetName, "Alpha")
            .Add(x => x.OnOutcome, EventCallback.Factory.Create<UiConfirmationResult>(this, r => outcome = r)));

        var dialog = cut.Find("[role='dialog']");
        Assert.Equal("true", dialog.GetAttribute("aria-modal"));

        cut.FindAll("button").First(b => b.TextContent.Contains("Cancel")).Click();
        Assert.Equal(UiConfirmationResult.Dismissed, outcome);

        cut.FindAll("button").First(b => b.TextContent.Contains("Confirm delete")).Click();
        Assert.Equal(UiConfirmationResult.Confirmed, outcome);
    }

    [Fact]
    public void ProjectEditorPage_EndToEnd_HandlesValidationConflictAndUnknownDeletion()
    {
        var driver = new RecordingFocusDriver();
        Services.AddSingleton<IFocusDriver>(driver);

        Assert.True(ProjectId.TryCreate("alpha", out var alphaId));
        Assert.True(NonEmptyText.TryCreate("Alpha", out var alphaName));
        var service = new StubService();
        var nav = new StubNavigation();
        var presenter = new ProjectEditorPresenter(
            service,
            nav,
            [new ProjectRecord(alphaId, alphaName, new DateOnly(2026, 6, 1), 1)]);

        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));

        var cut = Render<ProjectEditorPage>(p => p.Add(x => x.Presenter, presenter));
        var focusCountAfterOpen = driver.FocusCalls;
        Assert.True(focusCountAfterOpen >= 1);

        // Typing invalid date shows alert without saving
        var inputs = cut.FindAll("input");
        inputs[1].Input("2026-99");
        Assert.Contains("Enter a valid date as YYYY-MM-DD.", cut.Markup);
        Assert.Equal(focusCountAfterOpen, driver.FocusCalls); // typing did NOT re-trigger focus!

        // Restore valid date, trigger name conflict -> focuses Name field
        inputs = cut.FindAll("input");
        inputs[1].Input("2026-07-01");
        service.NextSaveOutcome = new ProjectSaveOutcome.NameConflict(alphaName);
        cut.FindAll("button").First(b => b.TextContent.Contains("Save")).Click();

        Assert.Contains("A project with this name already exists.", cut.Markup);
        Assert.True(driver.FocusCalls > focusCountAfterOpen);

        // Request delete -> confirm -> UnknownCompletion displays opaque ref & disables delete button
        var opaqueRef = new DiagnosticReference("REQ-408-XYZ");
        service.NextDeleteOutcome = new ProjectDeleteOutcome.UnknownCompletion(opaqueRef);
        cut.Find("button[aria-label='Delete project']").Click();
        cut.FindAll("button").First(b => b.TextContent.Contains("Confirm delete")).Click();

        Assert.Contains("REQ-408-XYZ", cut.Markup);
        Assert.True(cut.Find("button[aria-label='Delete project']").HasAttribute("disabled"));
    }

    private sealed class RecordingFocusDriver : IFocusDriver
    {
        public int FocusCalls { get; private set; }

        public ValueTask FocusElementAsync(ElementReference element)
        {
            FocusCalls++;
            return ValueTask.CompletedTask;
        }
    }

    private sealed class StubService : IProjectService
    {
        public ProjectSaveOutcome? NextSaveOutcome { get; set; }
        public ProjectDeleteOutcome? NextDeleteOutcome { get; set; }

        public Task<ProjectSaveOutcome> SaveAsync(ProjectSaveRequest request, CancellationToken ct = default) =>
            Task.FromResult(NextSaveOutcome ?? new ProjectSaveOutcome.Saved(
                new ProjectRecord(request.Id, request.Name, request.DueDate, 2)));

        public Task<ProjectDeleteOutcome> DeleteAsync(ProjectId id, CancellationToken ct = default) =>
            Task.FromResult(NextDeleteOutcome ?? new ProjectDeleteOutcome.Deleted(id));

        public Task<ProjectDeleteStatusOutcome> CheckDeleteStatusAsync(ProjectId id, CancellationToken ct = default) =>
            Task.FromResult<ProjectDeleteStatusOutcome>(new ProjectDeleteStatusOutcome.ConfirmedDeleted(id));
    }

    private sealed class StubNavigation : INavigationAdapter
    {
        public NavigationParseResult Parse(string rawLocation) => NavigationRouteCodec.Parse(rawLocation);
        public string Format(AppRoute route) => NavigationRouteCodec.Format(route);
        public ValueTask NavigateAsync(AppRoute route, CancellationToken ct = default) => ValueTask.CompletedTask;
    }
}
