using Tsui.Contracts;
using Tsui.Presentation;
using Xunit;

namespace Tsui.ProjectEditor.Tests;

public sealed class PresenterTests
{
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

    private static (ProjectEditorPresenter Presenter, FakeProjectService Service, FakeNavigationAdapter Nav) CreateSut()
    {
        var p1 = new ProjectRecord(Id("alpha"), Text("Alpha"), new DateOnly(2026, 6, 1), Revision: 5);
        var p2 = new ProjectRecord(Id("beta"), Text("Beta"), new DateOnly(2026, 7, 1), Revision: 2);
        var service = new FakeProjectService();
        var nav = new FakeNavigationAdapter();
        var presenter = new ProjectEditorPresenter(service, nav, [p1, p2]);
        return (presenter, service, nav);
    }

    [Fact]
    public async Task IncompleteDate_RemainsEditableDraft_AndBlocksSave()
    {
        var (presenter, service, _) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));

        presenter.UpdateDraftDueDate("2026-13-");

        Assert.Equal("2026-13-", presenter.State.DraftDueDate);
        Assert.NotNull(presenter.State.DateValidationError);
        Assert.True(presenter.State.HasUnsavedChanges);

        await presenter.SaveAsync();

        Assert.Equal(0, service.SaveCalls);
        Assert.Equal(
            new ProjectFocusTarget.Field(ProjectFieldId.DueDate),
            presenter.State.FocusRequest?.Target);
    }

    [Fact]
    public async Task Save_NameConflict_FocusesNameFieldWithAdvancingSequence()
    {
        var (presenter, service, _) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));
        var seqBefore = presenter.State.FocusRequest!.Sequence;

        presenter.UpdateDraftName("Beta");
        service.NextSaveOutcome = new ProjectSaveOutcome.NameConflict(Text("Beta"));

        await presenter.SaveAsync();

        Assert.Equal(1, service.SaveCalls);
        Assert.NotNull(presenter.State.NameValidationError);
        Assert.Equal(new ProjectFocusTarget.Field(ProjectFieldId.Name), presenter.State.FocusRequest?.Target);
        Assert.True(presenter.State.FocusRequest!.Sequence > seqBefore);
    }

    [Fact]
    public async Task DeleteConfirmation_DismissalPreservesDraftAndNeverCallsService()
    {
        var (presenter, service, _) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));
        presenter.UpdateDraftName("Alpha Draft");

        presenter.RequestDelete();
        Assert.IsType<DeleteResolutionState.PendingConfirmation>(presenter.State.DeleteState);

        await presenter.HandleDeleteConfirmationAsync(ConfirmationOutcome.Dismissed);

        Assert.Equal(0, service.DeleteCalls);
        Assert.IsType<DeleteResolutionState.Idle>(presenter.State.DeleteState);
        Assert.Equal("Alpha Draft", presenter.State.DraftName);
        Assert.True(presenter.State.HasUnsavedChanges);
    }

    [Fact]
    public async Task Delete_UnknownCompletion_BlocksDuplicateDelete_AndReconcilesStatus()
    {
        var (presenter, service, nav) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));
        presenter.UpdateDraftName("Alpha Draft");
        presenter.RequestDelete();

        var opaqueRef = new DiagnosticReference("CORR-9F2A");
        service.NextDeleteOutcome = new ProjectDeleteOutcome.UnknownCompletion(opaqueRef);

        await presenter.HandleDeleteConfirmationAsync(ConfirmationOutcome.Confirmed);

        var unknown = Assert.IsType<DeleteResolutionState.UnknownOutcome>(presenter.State.DeleteState);
        Assert.Equal(opaqueRef, unknown.Reference);
        Assert.Equal("Alpha Draft", presenter.State.DraftName);

        // Duplicate delete attempt must be ignored while outcome is unknown
        presenter.RequestDelete();
        Assert.IsType<DeleteResolutionState.UnknownOutcome>(presenter.State.DeleteState);

        service.NextStatusOutcome = new ProjectDeleteStatusOutcome.ConfirmedDeleted(Id("alpha"));
        await presenter.CheckDeleteStatusAsync();

        Assert.Equal(1, service.DeleteCalls);
        Assert.Equal(1, service.StatusCalls);
        Assert.IsType<AppRoute.ProjectList>(presenter.State.CurrentRoute);
        Assert.Equal(new ProjectFocusTarget.ListHeader(), presenter.State.FocusRequest?.Target);
        Assert.Contains(nav.NavigatedRoutes, r => r is AppRoute.ProjectList);
    }

    [Fact]
    public void SupersededRemoteUpdate_DoesNotOverwriteNewerRevision()
    {
        var (presenter, _, _) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));

        var staleRevision4 = new ProjectRecord(Id("alpha"), Text("Stale Name"), new DateOnly(2026, 1, 1), Revision: 4);
        presenter.ApplyRemoteUpdate(staleRevision4);

        Assert.Equal(5, presenter.State.ActiveRevision);
        Assert.Equal("Alpha", presenter.State.DraftName);

        var newerRevision6 = new ProjectRecord(Id("alpha"), Text("Alpha v6"), new DateOnly(2026, 8, 1), Revision: 6);
        presenter.ApplyRemoteUpdate(newerRevision6);

        Assert.Equal(6, presenter.State.ActiveRevision);
        Assert.Equal("Alpha v6", presenter.State.DraftName);
    }

    [Fact]
    public async Task RemoteDeletionOfActiveProject_LeavesItsAddressAndMovesFocusToSurvivingNeighborOrHeader()
    {
        var (presenter, _, nav) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));

        await presenter.ApplyRemoteDeletionAsync(Id("alpha"));

        // Without this the address keeps naming the deleted project, and a reload finds nothing there.
        Assert.Equal([new AppRoute.ProjectList()], nav.NavigatedRoutes);
        Assert.IsType<AppRoute.ProjectList>(presenter.State.CurrentRoute);
        Assert.Equal(new ProjectFocusTarget.ListItem(Id("beta")), presenter.State.FocusRequest?.Target);

        // Re-open beta and delete the final project -> falls back to ListHeader
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/beta"));
        await presenter.ApplyRemoteDeletionAsync(Id("beta"));
        Assert.Equal(new ProjectFocusTarget.ListHeader(), presenter.State.FocusRequest?.Target);
    }

    [Fact]
    public async Task GuardedNavigation_StayPreservesDraft_DiscardNavigates()
    {
        var (presenter, _, nav) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));
        presenter.UpdateDraftName("Unsaved Edit");

        await presenter.RequestNavigationAsync(new AppRoute.ProjectList());

        Assert.Empty(nav.NavigatedRoutes);
        Assert.IsType<AppRoute.ProjectList>(presenter.State.PendingNavigationTarget);

        await presenter.HandleUnsavedChangesAsync(UnsavedChangesOutcome.Stay);

        Assert.Empty(nav.NavigatedRoutes);
        Assert.Null(presenter.State.PendingNavigationTarget);
        Assert.Equal("Unsaved Edit", presenter.State.DraftName);

        await presenter.RequestNavigationAsync(new AppRoute.ProjectList());
        await presenter.HandleUnsavedChangesAsync(UnsavedChangesOutcome.Discard);

        Assert.Single(nav.NavigatedRoutes);
        Assert.IsType<AppRoute.ProjectList>(presenter.State.CurrentRoute);
        Assert.False(presenter.State.HasUnsavedChanges);
    }

    [Fact]
    public void InvalidRoute_OpensRecoveryWithFocusOnRecoveryAction()
    {
        var (presenter, _, _) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/does-not-exist"));

        Assert.Equal("/projects/does-not-exist", presenter.State.InvalidRouteLocation);
        Assert.Equal(new ProjectFocusTarget.RecoveryAction(), presenter.State.FocusRequest?.Target);
    }

    [Fact]
    public async Task ConfirmingDelete_MovesFocusToTheEditor_BecauseTheDeleteActionBecomesUnavailable()
    {
        var (presenter, service, _) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));
        presenter.RequestDelete();
        var sequence = presenter.State.FocusRequest!.Sequence;
        service.NextDeleteOutcome = new ProjectDeleteOutcome.UnknownCompletion(null);

        await presenter.HandleDeleteConfirmationAsync(ConfirmationOutcome.Confirmed);

        Assert.Equal(new ProjectFocusTarget.Field(ProjectFieldId.Name), presenter.State.FocusRequest?.Target);
        Assert.True(presenter.State.FocusRequest!.Sequence > sequence);

        // Checking removes the banner that holds the focused button, so focus moves again.
        sequence = presenter.State.FocusRequest!.Sequence;
        service.NextStatusOutcome = new ProjectDeleteStatusOutcome.StillUnknown(null);
        await presenter.CheckDeleteStatusAsync();

        Assert.Equal(new ProjectFocusTarget.Field(ProjectFieldId.Name), presenter.State.FocusRequest?.Target);
        Assert.True(presenter.State.FocusRequest!.Sequence > sequence);
    }

    [Theory]
    [InlineData("/projects/alpha")]
    [InlineData("/projects/missing")]
    public void ReturningToTheList_FocusesItsHeader_BecauseThePreviousViewIsGone(string from)
    {
        var (presenter, _, _) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects"));
        Assert.Null(presenter.State.FocusRequest); // the first view takes no focus

        presenter.OpenRoute(NavigationRouteCodec.Parse(from));
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects"));

        Assert.Equal(new ProjectFocusTarget.ListHeader(), presenter.State.FocusRequest?.Target);
    }

    [Fact]
    public async Task UnsavedChangesQuestion_ReplacesAnUnansweredDeleteConfirmation()
    {
        var (presenter, _, _) = CreateSut();
        presenter.OpenRoute(NavigationRouteCodec.Parse("/projects/alpha"));
        presenter.UpdateDraftName("Alpha draft");
        presenter.RequestDelete();

        await presenter.RequestNavigationAsync(new AppRoute.ProjectList()); // for example browser Back

        Assert.NotNull(presenter.State.PendingNavigationTarget);
        Assert.IsType<DeleteResolutionState.Idle>(presenter.State.DeleteState);
    }

    private sealed class FakeProjectService : IProjectService
    {
        public int SaveCalls { get; private set; }
        public int DeleteCalls { get; private set; }
        public int StatusCalls { get; private set; }

        public ProjectSaveOutcome? NextSaveOutcome { get; set; }
        public ProjectDeleteOutcome? NextDeleteOutcome { get; set; }
        public ProjectDeleteStatusOutcome? NextStatusOutcome { get; set; }

        public Task<ProjectSaveOutcome> SaveAsync(ProjectSaveRequest request, CancellationToken ct = default)
        {
            SaveCalls++;
            return Task.FromResult(NextSaveOutcome ?? new ProjectSaveOutcome.Saved(
                new ProjectRecord(request.Id, request.Name, request.DueDate, Revision: 99)));
        }

        public Task<ProjectDeleteOutcome> DeleteAsync(ProjectId id, CancellationToken ct = default)
        {
            DeleteCalls++;
            return Task.FromResult(NextDeleteOutcome ?? new ProjectDeleteOutcome.Deleted(id));
        }

        public Task<ProjectDeleteStatusOutcome> CheckDeleteStatusAsync(ProjectId id, CancellationToken ct = default)
        {
            StatusCalls++;
            return Task.FromResult(NextStatusOutcome ?? new ProjectDeleteStatusOutcome.ConfirmedDeleted(id));
        }
    }

    private sealed class FakeNavigationAdapter : INavigationAdapter
    {
        public List<AppRoute> NavigatedRoutes { get; } = [];

        public NavigationParseResult Parse(string rawLocation) => NavigationRouteCodec.Parse(rawLocation);
        public string Format(AppRoute route) => NavigationRouteCodec.Format(route);

        public ValueTask NavigateAsync(AppRoute route, CancellationToken ct = default)
        {
            NavigatedRoutes.Add(route);
            return ValueTask.CompletedTask;
        }
    }
}
