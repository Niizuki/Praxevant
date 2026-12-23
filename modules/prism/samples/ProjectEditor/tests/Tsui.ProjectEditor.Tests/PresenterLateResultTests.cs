using Tsui.Contracts;
using Tsui.Presentation;
using Xunit;

namespace Tsui.ProjectEditor.Tests;

/// <summary>
/// Results that arrive after the user moved on or kept typing (PRISM-EXPLICIT-STATE).
/// </summary>
public sealed class PresenterLateResultTests
{
    private static readonly DateOnly AlphaDue = new(2026, 6, 1);
    private readonly DeferredProjectService _service = new();
    private readonly RecordingNavigation _navigation = new();
    private readonly ProjectEditorPresenter _presenter;

    public PresenterLateResultTests()
    {
        _presenter = new ProjectEditorPresenter(
            _service,
            _navigation,
            [
                new ProjectRecord(Id("alpha"), Text("Alpha"), AlphaDue, Revision: 5),
                new ProjectRecord(Id("beta"), Text("Beta"), new DateOnly(2026, 7, 1), Revision: 2)
            ]);
        Open("alpha");
    }

    public static TheoryData<ProjectDeleteOutcome> UnfinishedDeleteOutcomes =>
    [
        new ProjectDeleteOutcome.UnknownCompletion(new DiagnosticReference("REF-1")),
        new ProjectDeleteOutcome.Forbidden(),
        new ProjectDeleteOutcome.ServiceUnavailable(new DiagnosticReference("REF-2"))
    ];

    [Theory]
    [MemberData(nameof(UnfinishedDeleteOutcomes))]
    public async Task LateDeleteOutcome_LeavesTheOtherOpenProjectAlone_AndShowsOnItsOwnProject(ProjectDeleteOutcome outcome)
    {
        var delete = ConfirmDelete();
        Open("beta");
        _presenter.UpdateDraftName("Beta draft");
        var focusBefore = _presenter.State.FocusRequest;

        _service.Delete.SetResult(outcome);
        await delete;

        Assert.IsType<DeleteResolutionState.Idle>(_presenter.State.DeleteState);
        Assert.Equal("Beta draft", _presenter.State.DraftName);
        Assert.Equal(focusBefore, _presenter.State.FocusRequest);

        Open("alpha");
        Assert.IsNotType<DeleteResolutionState.Idle>(_presenter.State.DeleteState);
    }

    [Fact]
    public async Task ReturningToAProjectWhoseDeleteIsUnresolved_StillBlocksADuplicateDelete()
    {
        var delete = ConfirmDelete();
        Open("beta");
        Open("alpha");

        _presenter.RequestDelete();
        Assert.IsType<DeleteResolutionState.InProgress>(_presenter.State.DeleteState);

        _service.Delete.SetResult(new ProjectDeleteOutcome.UnknownCompletion(null));
        await delete;
        Open("beta");
        Open("alpha");

        _presenter.RequestDelete();
        Assert.IsType<DeleteResolutionState.UnknownOutcome>(_presenter.State.DeleteState);
        Assert.Equal(1, _service.DeleteCalls);
    }

    [Fact]
    public async Task RefusedDelete_IsNotShownAgainAfterTheUserSawItAndLeft()
    {
        var delete = ConfirmDelete();
        _service.Delete.SetResult(new ProjectDeleteOutcome.Forbidden());
        await delete;
        Assert.IsType<DeleteResolutionState.Refused>(_presenter.State.DeleteState);

        Open("beta");
        Open("alpha");

        Assert.IsType<DeleteResolutionState.Idle>(_presenter.State.DeleteState);
    }

    [Fact]
    public async Task LateConfirmedDeletion_RemovesItsProject_AndKeepsTheOpenProjectsConfirmation()
    {
        var delete = ConfirmDelete();
        Open("beta");
        _presenter.RequestDelete();

        _service.Delete.SetResult(new ProjectDeleteOutcome.Deleted(Id("alpha")));
        await delete;

        Assert.DoesNotContain(_presenter.State.Projects, p => p.Id == Id("alpha"));
        var pending = Assert.IsType<DeleteResolutionState.PendingConfirmation>(_presenter.State.DeleteState);
        Assert.Equal(Id("beta"), pending.Id);
    }

    public static TheoryData<ProjectDeleteStatusOutcome> UnfinishedStatusOutcomes =>
    [
        new ProjectDeleteStatusOutcome.StillUnknown(null),
        new ProjectDeleteStatusOutcome.StillExists(new ProjectRecord(Id("alpha"), Text("Alpha"), AlphaDue, 5))
    ];

    [Theory]
    [MemberData(nameof(UnfinishedStatusOutcomes))]
    public async Task LateDeleteStatus_LeavesTheOtherOpenProjectAlone(ProjectDeleteStatusOutcome status)
    {
        var delete = ConfirmDelete();
        _service.Delete.SetResult(new ProjectDeleteOutcome.UnknownCompletion(null));
        await delete;
        var check = _presenter.CheckDeleteStatusAsync();
        Open("beta");

        _service.Status.SetResult(status);
        await check;

        Assert.IsType<DeleteResolutionState.Idle>(_presenter.State.DeleteState);
    }

    [Fact]
    public async Task DeleteStatus_StillExistsWithASupersededRecord_KeepsTheNewerOne()
    {
        var delete = ConfirmDelete();
        _service.Delete.SetResult(new ProjectDeleteOutcome.UnknownCompletion(null));
        await delete;
        var check = _presenter.CheckDeleteStatusAsync();
        _presenter.ApplyRemoteUpdate(new ProjectRecord(Id("alpha"), Text("Alpha v7"), AlphaDue, 7));

        _service.Status.SetResult(new ProjectDeleteStatusOutcome.StillExists(
            new ProjectRecord(Id("alpha"), Text("Alpha v6"), AlphaDue, 6)));
        await check;

        Assert.Equal("Alpha v7", Saved("alpha").Name.Value);
        Assert.IsType<DeleteResolutionState.Refused>(_presenter.State.DeleteState);
    }

    public static TheoryData<ProjectSaveOutcome> FailedSaveOutcomes =>
    [
        new ProjectSaveOutcome.NameConflict(Text("Taken")),
        new ProjectSaveOutcome.Forbidden(),
        new ProjectSaveOutcome.ServiceUnavailable(new DiagnosticReference("REF-3"))
    ];

    [Theory]
    [MemberData(nameof(FailedSaveOutcomes))]
    public async Task LateSaveFailure_LeavesTheOtherOpenProjectAlone(ProjectSaveOutcome outcome)
    {
        _presenter.UpdateDraftName("Taken");
        var save = _presenter.SaveAsync();
        Open("beta");
        var focusBefore = _presenter.State.FocusRequest;

        _service.Save.SetResult(outcome);
        await save;

        Assert.Null(_presenter.State.NameValidationError);
        Assert.Null(_presenter.State.SaveError);
        Assert.Null(_presenter.State.SaveDiagnosticReference);
        Assert.Equal(focusBefore, _presenter.State.FocusRequest);
        Assert.False(_presenter.State.IsSaving);
    }

    [Fact]
    public async Task LateNameConflict_AfterTheNameChanged_ReportsTheSubmittedNameWithoutMarkingTheNewOne()
    {
        _presenter.UpdateDraftName("Taken");
        var save = _presenter.SaveAsync();
        _presenter.UpdateDraftName("Something else");
        var focusBefore = _presenter.State.FocusRequest;

        _service.Save.SetResult(new ProjectSaveOutcome.NameConflict(Text("Taken")));
        await save;

        Assert.Null(_presenter.State.NameValidationError);
        Assert.Contains("Taken", _presenter.State.SaveError);
        Assert.Equal("Something else", _presenter.State.DraftName);
        Assert.Equal(focusBefore, _presenter.State.FocusRequest);
    }

    [Fact]
    public async Task Saved_KeepsTextTypedDuringTheSave_AsAnUnsavedDraft()
    {
        _presenter.UpdateDraftName("Alpha two");
        var save = _presenter.SaveAsync();
        _presenter.UpdateDraftName("Alpha two and more");
        _presenter.UpdateDraftDueDate("2026-0");

        CompleteSave("Alpha two", revision: 6);
        await save;

        Assert.Equal("Alpha two", Saved("alpha").Name.Value);
        Assert.Equal(6, _presenter.State.ActiveRevision);
        Assert.Equal("Alpha two and more", _presenter.State.DraftName);
        Assert.Equal("2026-0", _presenter.State.DraftDueDate);
        Assert.NotNull(_presenter.State.DateValidationError);
        Assert.True(_presenter.State.HasUnsavedChanges);
    }

    [Fact]
    public async Task Saved_AfterRevertingToTheOldNameDuringTheSave_KeepsTheRevertAsUnsaved()
    {
        _presenter.UpdateDraftName("Alpha two");
        var save = _presenter.SaveAsync();
        _presenter.UpdateDraftName("Alpha");
        Assert.False(_presenter.State.HasUnsavedChanges);

        CompleteSave("Alpha two", revision: 6);
        await save;

        Assert.Equal("Alpha", _presenter.State.DraftName);
        Assert.True(_presenter.State.HasUnsavedChanges);
    }

    [Fact]
    public async Task Saved_AfterLeavingAndReturning_ShowsTheSavedValuesAsClean()
    {
        _presenter.UpdateDraftName("Alpha two");
        var save = _presenter.SaveAsync();
        _presenter.UpdateDraftName("Typed, then discarded by leaving");
        Open("beta");
        Open("alpha");

        CompleteSave("Alpha two", revision: 6);
        await save;

        Assert.Equal("Alpha two", _presenter.State.DraftName);
        Assert.False(_presenter.State.HasUnsavedChanges);
    }

    [Fact]
    public async Task Saved_SupersededByANewerRemoteUpdate_DoesNotReplaceIt()
    {
        _presenter.UpdateDraftName("Alpha two");
        var save = _presenter.SaveAsync();
        _presenter.ApplyRemoteUpdate(new ProjectRecord(Id("alpha"), Text("Alpha v7"), AlphaDue, 7));

        CompleteSave("Alpha two", revision: 6);
        await save;

        Assert.Equal("Alpha v7", Saved("alpha").Name.Value);
        Assert.Equal(7, _presenter.State.ActiveRevision);
        Assert.Equal("Alpha v7", _presenter.State.DraftName);
        Assert.False(_presenter.State.HasUnsavedChanges);
    }

    [Fact]
    public async Task Saved_AfterTheProjectWasDeletedRemotely_DoesNotBringItBack()
    {
        _presenter.UpdateDraftName("Alpha two");
        var save = _presenter.SaveAsync();
        await _presenter.ApplyRemoteDeletionAsync(Id("alpha"));

        CompleteSave("Alpha two", revision: 6);
        await save;

        Assert.DoesNotContain(_presenter.State.Projects, p => p.Id == Id("alpha"));
    }

    [Fact]
    public async Task ConfirmedDeletion_DropsTheDraftBeforeNavigating_SoTheUnsavedGuardStaysQuiet()
    {
        _presenter.UpdateDraftName("Alpha draft");
        bool? dirtyWhileNavigating = null;
        _navigation.OnNavigate = () => dirtyWhileNavigating = _presenter.State.HasUnsavedChanges;

        var delete = ConfirmDelete();
        _service.Delete.SetResult(new ProjectDeleteOutcome.Deleted(Id("alpha")));
        await delete;

        Assert.False(dirtyWhileNavigating);
    }

    [Fact]
    public async Task DeletionWhileTheUnsavedChangesQuestionIsOpen_ClosesTheQuestion()
    {
        _presenter.UpdateDraftName("Alpha draft");
        await _presenter.RequestNavigationAsync(new AppRoute.ProjectDetail(Id("beta")));
        Assert.NotNull(_presenter.State.PendingNavigationTarget);

        await _presenter.ApplyRemoteDeletionAsync(Id("alpha"));

        Assert.Null(_presenter.State.PendingNavigationTarget);
    }

    private void Open(string id) => _presenter.OpenRoute(NavigationRouteCodec.Parse($"/projects/{id}"));

    private Task ConfirmDelete()
    {
        _presenter.RequestDelete();
        return _presenter.HandleDeleteConfirmationAsync(ConfirmationOutcome.Confirmed);
    }

    private void CompleteSave(string name, long revision) =>
        _service.Save.SetResult(new ProjectSaveOutcome.Saved(
            new ProjectRecord(Id("alpha"), Text(name), AlphaDue, revision)));

    private ProjectRecord Saved(string id) => _presenter.State.Projects.Single(p => p.Id == Id(id));

    private static ProjectId Id(string value)
    {
        Assert.True(ProjectId.TryCreate(value, out var id));
        return id;
    }

    private static NonEmptyText Text(string value)
    {
        Assert.True(NonEmptyText.TryCreate(value, out var text));
        return text;
    }

    private sealed class DeferredProjectService : IProjectService
    {
        public TaskCompletionSource<ProjectSaveOutcome> Save { get; } = new();
        public TaskCompletionSource<ProjectDeleteOutcome> Delete { get; } = new();
        public TaskCompletionSource<ProjectDeleteStatusOutcome> Status { get; } = new();
        public int DeleteCalls { get; private set; }

        public Task<ProjectSaveOutcome> SaveAsync(ProjectSaveRequest request, CancellationToken ct = default) => Save.Task;

        public Task<ProjectDeleteOutcome> DeleteAsync(ProjectId id, CancellationToken ct = default)
        {
            DeleteCalls++;
            return Delete.Task;
        }

        public Task<ProjectDeleteStatusOutcome> CheckDeleteStatusAsync(ProjectId id, CancellationToken ct = default) => Status.Task;
    }

    private sealed class RecordingNavigation : INavigationAdapter
    {
        public Action? OnNavigate { get; set; }

        public NavigationParseResult Parse(string rawLocation) => NavigationRouteCodec.Parse(rawLocation);
        public string Format(AppRoute route) => NavigationRouteCodec.Format(route);

        public ValueTask NavigateAsync(AppRoute route, CancellationToken ct = default)
        {
            OnNavigate?.Invoke();
            return ValueTask.CompletedTask;
        }
    }
}
