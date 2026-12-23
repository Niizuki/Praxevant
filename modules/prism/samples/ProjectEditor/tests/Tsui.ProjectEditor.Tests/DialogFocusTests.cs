using AngleSharp.Dom;
using Bunit;
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Web;
using Microsoft.Extensions.DependencyInjection;
using Tsui.Composition;
using Tsui.Contracts;
using Tsui.Presentation;
using Tsui.UiSystem;
using Tsui.UiSystem.Components;
using Xunit;

namespace Tsui.ProjectEditor.Tests;

/// <summary>
/// Focus entry, containment and return of the shared dialogs, through the composed page (PRISM-INTERACTIONS).
/// These tests see which element the UI system asks the browser to focus. They cannot see what a browser then does.
/// </summary>
public sealed class DialogFocusTests : BunitContext
{
    private const string DeleteButton = "button[aria-label='Delete project']";
    private const string NameInput = "input";
    private const string ListHeader = "h1";

    private readonly RecordingFocusDriver _driver = new();
    private readonly DeferredService _service = new();
    private readonly ProjectEditorPresenter _presenter;
    private readonly IRenderedComponent<ProjectEditorPage> _page;

    // bUnit shows an element's reference only until the element renders again, so the tests read them at the start.
    private readonly Dictionary<string, string> _references;

    public DialogFocusTests()
    {
        Services.AddSingleton<IFocusDriver>(_driver);
        _presenter = new ProjectEditorPresenter(_service, new StubNavigation(), [Project("alpha", "Alpha"), Project("beta", "Beta")]);
        _presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));
        _page = Render<ProjectEditorPage>(p => p.Add(x => x.Presenter, _presenter));
        _references = new[] { DeleteButton, NameInput, ListHeader }.ToDictionary(s => s, s => ReferenceOf(_page.Find(s)));
    }

    [Theory]
    [InlineData(Dialog.DeleteConfirmation, "Cancel")]
    [InlineData(Dialog.UnsavedChanges, "Stay and keep editing")]
    public void OpeningADialog_FocusesItsSafeAction_AndMakesTheRestOfThePageInert(Dialog dialog, string safeAction)
    {
        Assert.Empty(_page.FindAll("[inert]"));

        Open(dialog);

        var safeButton = _page.FindComponents<TsuiButton>().Single(b => b.Markup.Contains(safeAction));
        Assert.Equal(safeButton.Instance.Element.Id, _driver.Focused[^1].Id);
        Assert.NotNull(_page.Find(DeleteButton).Closest("[inert]"));
        Assert.Null(_page.Find("[role='dialog']").Closest("[inert]"));
    }

    [Theory]
    [InlineData(Dialog.DeleteConfirmation, DeleteButton)]
    [InlineData(Dialog.UnsavedChanges, NameInput)]
    public void Escape_DismissesTheDialog_AndReturnsFocusOnce(Dialog dialog, string returnsTo)
    {
        Open(dialog);
        var callsWhileOpen = _driver.Focused.Count;

        _page.Find("[role='dialog']").KeyDown(new KeyboardEventArgs { Key = "Escape" });

        Assert.Empty(_page.FindAll("[role='dialog']"));
        Assert.Empty(_page.FindAll("[inert]"));
        AssertFocused(returnsTo);

        _page.Render();
        Assert.Equal(callsWhileOpen + 1, _driver.Focused.Count);
    }

    [Fact]
    public void Cancel_ReturnsFocusToTheDeleteAction()
    {
        Open(Dialog.DeleteConfirmation);

        Button("Cancel").Click();

        AssertFocused(DeleteButton);
    }

    [Fact]
    public void ConfirmingDelete_FocusesTheEditor_WhileTheDeleteActionIsUnavailable()
    {
        Open(Dialog.DeleteConfirmation);

        Button("Confirm delete").Click();

        Assert.True(_page.Find(DeleteButton).HasAttribute("disabled"));
        AssertFocused(NameInput);
    }

    [Fact]
    public void DiscardingTheDraft_FocusesTheDestination()
    {
        Open(Dialog.UnsavedChanges);

        Button("Discard changes").Click();

        AssertFocused(ListHeader);
    }

    [Fact]
    public async Task FocusRequestedWhileADialogIsOpen_WaitsUntilItCloses()
    {
        await _page.InvokeAsync(() => _presenter.UpdateDraftName("Beta"));
        var save = _page.InvokeAsync(() => _presenter.SaveAsync());
        Open(Dialog.DeleteConfirmation);
        var callsWhileOpen = _driver.Focused.Count;

        await _page.InvokeAsync(() => _service.Save.SetResult(new ProjectSaveOutcome.NameConflict(Text("Beta"))));
        await save;

        Assert.NotNull(_presenter.State.NameValidationError);
        Assert.Equal(callsWhileOpen, _driver.Focused.Count);

        Button("Cancel").Click();

        AssertFocused(NameInput);
    }

    [Fact]
    public async Task SaveInProgress_KeepsTheSaveButtonFocusable()
    {
        Button("Save").Click();

        // A browser takes focus away from a disabled control, so progress must not disable the button just used.
        Assert.False(Button("Save").HasAttribute("disabled"));
        Assert.Equal("true", Button("Save").GetAttribute("aria-disabled"));

        Button("Save").Click();
        Assert.Equal(1, _service.SaveCalls);

        await _page.InvokeAsync(() => _service.Save.SetResult(new ProjectSaveOutcome.Forbidden()));
        Assert.False(Button("Save").HasAttribute("aria-disabled"));
    }

    public enum Dialog
    {
        DeleteConfirmation,
        UnsavedChanges
    }

    private void Open(Dialog dialog)
    {
        if (dialog == Dialog.DeleteConfirmation)
        {
            _page.Find(DeleteButton).Click();
        }
        else
        {
            _page.Find(NameInput).Input("Alpha draft");
            _page.InvokeAsync(() => _presenter.RequestNavigationAsync(new AppRoute.ProjectList()));
        }

        _page.Find("[role='dialog']");
    }

    private IElement Button(string text) => _page.FindAll("button").Single(b => b.TextContent.Contains(text));

    private void AssertFocused(string selector) => Assert.Equal(_references[selector], _driver.Focused[^1].Id);

    private static string ReferenceOf(IElement element)
    {
        var reference = element.GetAttribute("blazor:elementReference");
        Assert.False(string.IsNullOrEmpty(reference), "bUnit no longer shows this element's reference.");
        return reference;
    }

    private static NonEmptyText Text(string value)
    {
        Assert.True(NonEmptyText.TryCreate(value, out var text));
        return text;
    }

    private static ProjectRecord Project(string id, string name)
    {
        Assert.True(ProjectId.TryCreate(id, out var projectId));
        return new ProjectRecord(projectId, Text(name), new DateOnly(2026, 6, 1), 1);
    }

    private sealed class RecordingFocusDriver : IFocusDriver
    {
        public List<ElementReference> Focused { get; } = [];

        public ValueTask FocusElementAsync(ElementReference element)
        {
            Focused.Add(element);
            return ValueTask.CompletedTask;
        }
    }

    private sealed class DeferredService : IProjectService
    {
        public TaskCompletionSource<ProjectSaveOutcome> Save { get; } = new();

        public int SaveCalls { get; private set; }

        public Task<ProjectSaveOutcome> SaveAsync(ProjectSaveRequest request, CancellationToken ct = default)
        {
            SaveCalls++;
            return Save.Task;
        }

        public Task<ProjectDeleteOutcome> DeleteAsync(ProjectId id, CancellationToken ct = default) =>
            new TaskCompletionSource<ProjectDeleteOutcome>().Task;

        public Task<ProjectDeleteStatusOutcome> CheckDeleteStatusAsync(ProjectId id, CancellationToken ct = default) =>
            new TaskCompletionSource<ProjectDeleteStatusOutcome>().Task;
    }

    private sealed class StubNavigation : INavigationAdapter
    {
        public NavigationParseResult Parse(string rawLocation) => NavigationRouteCodec.Parse(rawLocation);
        public string Format(AppRoute route) => NavigationRouteCodec.Format(route);
        public ValueTask NavigateAsync(AppRoute route, CancellationToken ct = default) => ValueTask.CompletedTask;
    }
}
