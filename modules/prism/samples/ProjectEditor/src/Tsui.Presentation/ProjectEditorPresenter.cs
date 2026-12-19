using System.Globalization;
using Tsui.Contracts;

namespace Tsui.Presentation;

/// <summary>
/// Pure presentation state machine free of UI framework and transport APIs (TSUI-02, TSUI-10..13).
/// </summary>
public sealed class ProjectEditorPresenter
{
    private readonly IProjectService _service;
    private readonly INavigationAdapter _navigation;
    private long _focusSequence;

    public ProjectEditorState State { get; private set; }

    public event Action? StateChanged;

    public ProjectEditorPresenter(
        IProjectService service,
        INavigationAdapter navigation,
        IEnumerable<ProjectRecord> initialProjects)
    {
        _service = service;
        _navigation = navigation;

        var projects = initialProjects.ToList();
        State = new ProjectEditorState(
            CurrentRoute: new AppRoute.ProjectList(),
            Projects: projects,
            ActiveProjectId: null,
            ActiveRevision: 0,
            DraftName: string.Empty,
            DraftDueDate: string.Empty,
            NameValidationError: null,
            DateValidationError: null,
            HasUnsavedChanges: false,
            IsSaving: false,
            SaveError: null,
            SaveDiagnosticReference: null,
            DeleteState: new DeleteResolutionState.Idle(),
            PendingNavigationTarget: null,
            InvalidRouteLocation: null,
            FocusRequest: null);
    }

    public void OpenRoute(NavigationParseResult parseResult)
    {
        switch (parseResult)
        {
            case NavigationParseResult.InvalidRoute invalid:
                SetState(State with
                {
                    InvalidRouteLocation = invalid.RawLocation,
                    ActiveProjectId = null,
                    PendingNavigationTarget = null,
                    DeleteState = new DeleteResolutionState.Idle(),
                    FocusRequest = NextFocus(new ProjectFocusTarget.RecoveryAction())
                });
                break;

            case NavigationParseResult.Matched(AppRoute.ProjectList):
                SetState(State with
                {
                    CurrentRoute = new AppRoute.ProjectList(),
                    InvalidRouteLocation = null,
                    ActiveProjectId = null,
                    ActiveRevision = 0,
                    DraftName = string.Empty,
                    DraftDueDate = string.Empty,
                    NameValidationError = null,
                    DateValidationError = null,
                    HasUnsavedChanges = false,
                    SaveError = null,
                    SaveDiagnosticReference = null,
                    DeleteState = new DeleteResolutionState.Idle(),
                    PendingNavigationTarget = null
                });
                break;

            case NavigationParseResult.Matched(AppRoute.ProjectDetail detail):
                var match = State.Projects.FirstOrDefault(p => p.Id == detail.Id);
                if (match is null)
                {
                    SetState(State with
                    {
                        InvalidRouteLocation = _navigation.Format(detail),
                        ActiveProjectId = null,
                        PendingNavigationTarget = null,
                        FocusRequest = NextFocus(new ProjectFocusTarget.RecoveryAction())
                    });
                    return;
                }

                SetState(State with
                {
                    CurrentRoute = detail,
                    InvalidRouteLocation = null,
                    ActiveProjectId = match.Id,
                    ActiveRevision = match.Revision,
                    DraftName = match.Name.Value,
                    DraftDueDate = match.DueDate.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture),
                    NameValidationError = null,
                    DateValidationError = null,
                    HasUnsavedChanges = false,
                    SaveError = null,
                    SaveDiagnosticReference = null,
                    DeleteState = new DeleteResolutionState.Idle(),
                    PendingNavigationTarget = null,
                    FocusRequest = NextFocus(new ProjectFocusTarget.Field(ProjectFieldId.Name))
                });
                break;
        }
    }

    public void UpdateDraftName(string rawName)
    {
        var active = GetActiveSavedProject();
        var nameError = NonEmptyText.TryCreate(rawName, out _)
            ? null
            : "Project name is required.";
        var dirty = active is not null &&
            (!string.Equals(rawName, active.Name.Value, StringComparison.Ordinal) ||
             !string.Equals(State.DraftDueDate, active.DueDate.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture), StringComparison.Ordinal));

        SetState(State with
        {
            DraftName = rawName,
            NameValidationError = nameError,
            HasUnsavedChanges = dirty,
            SaveError = null,
            SaveDiagnosticReference = null
        });
    }

    public void UpdateDraftDueDate(string rawDate)
    {
        var active = GetActiveSavedProject();
        var dateError = TryParseIsoDate(rawDate, out _)
            ? null
            : "Enter a valid date as YYYY-MM-DD.";
        var dirty = active is not null &&
            (!string.Equals(State.DraftName, active.Name.Value, StringComparison.Ordinal) ||
             !string.Equals(rawDate, active.DueDate.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture), StringComparison.Ordinal));

        SetState(State with
        {
            DraftDueDate = rawDate,
            DateValidationError = dateError,
            HasUnsavedChanges = dirty,
            SaveError = null,
            SaveDiagnosticReference = null
        });
    }

    public async Task SaveAsync(CancellationToken ct = default)
    {
        if (State.ActiveProjectId is not { } activeId || State.IsSaving)
        {
            return;
        }

        var nameValid = NonEmptyText.TryCreate(State.DraftName, out var validName);
        var dateValid = TryParseIsoDate(State.DraftDueDate, out var validDate);

        if (!nameValid || !dateValid)
        {
            var firstInvalid = !nameValid ? ProjectFieldId.Name : ProjectFieldId.DueDate;
            SetState(State with
            {
                NameValidationError = nameValid ? null : "Project name is required.",
                DateValidationError = dateValid ? null : "Enter a valid date as YYYY-MM-DD.",
                FocusRequest = NextFocus(new ProjectFocusTarget.Field(firstInvalid))
            });
            return;
        }

        SetState(State with { IsSaving = true, SaveError = null, SaveDiagnosticReference = null });

        var outcome = await _service.SaveAsync(new ProjectSaveRequest(activeId, validName, validDate), ct);
        switch (outcome)
        {
            case ProjectSaveOutcome.Saved saved:
                var updatedList = ReplaceProject(State.Projects, saved.Project);
                var stillViewingSame = State.ActiveProjectId == saved.Project.Id;
                SetState(State with
                {
                    Projects = updatedList,
                    ActiveRevision = stillViewingSame ? saved.Project.Revision : State.ActiveRevision,
                    DraftName = stillViewingSame ? saved.Project.Name.Value : State.DraftName,
                    DraftDueDate = stillViewingSame
                        ? saved.Project.DueDate.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture)
                        : State.DraftDueDate,
                    HasUnsavedChanges = stillViewingSame ? false : State.HasUnsavedChanges,
                    IsSaving = false,
                    SaveError = null,
                    SaveDiagnosticReference = null
                });
                break;

            case ProjectSaveOutcome.NameConflict:
                SetState(State with
                {
                    IsSaving = false,
                    NameValidationError = "A project with this name already exists.",
                    FocusRequest = NextFocus(new ProjectFocusTarget.Field(ProjectFieldId.Name))
                });
                break;

            case ProjectSaveOutcome.Forbidden:
                SetState(State with
                {
                    IsSaving = false,
                    SaveError = "You no longer have permission to save this project."
                });
                break;

            case ProjectSaveOutcome.ServiceUnavailable unavailable:
                SetState(State with
                {
                    IsSaving = false,
                    SaveError = "Save failed because the service is unavailable.",
                    SaveDiagnosticReference = unavailable.Reference
                });
                break;
        }
    }

    public void RequestDelete()
    {
        if (State.ActiveProjectId is not { } activeId)
        {
            return;
        }

        if (State.DeleteState is DeleteResolutionState.InProgress or DeleteResolutionState.UnknownOutcome)
        {
            return;
        }

        var displayName = string.IsNullOrWhiteSpace(State.DraftName) ? activeId.Value : State.DraftName;
        SetState(State with
        {
            DeleteState = new DeleteResolutionState.PendingConfirmation(activeId, displayName, State.HasUnsavedChanges)
        });
    }

    public async Task HandleDeleteConfirmationAsync(ConfirmationOutcome outcome, CancellationToken ct = default)
    {
        if (State.DeleteState is not DeleteResolutionState.PendingConfirmation pending)
        {
            return;
        }

        if (outcome == ConfirmationOutcome.Dismissed)
        {
            SetState(State with { DeleteState = new DeleteResolutionState.Idle() });
            return;
        }

        SetState(State with { DeleteState = new DeleteResolutionState.InProgress() });

        var result = await _service.DeleteAsync(pending.Id, ct);
        switch (result)
        {
            case ProjectDeleteOutcome.Deleted deleted:
                await ApplyConfirmedDeletionAsync(deleted.Id, ct);
                break;

            case ProjectDeleteOutcome.Forbidden:
                SetState(State with
                {
                    DeleteState = new DeleteResolutionState.Refused(
                        "Deletion was refused because permission was revoked. Your draft is preserved.")
                });
                break;

            case ProjectDeleteOutcome.UnknownCompletion unknown:
                SetState(State with
                {
                    DeleteState = new DeleteResolutionState.UnknownOutcome(pending.Id, unknown.Reference)
                });
                break;

            case ProjectDeleteOutcome.ServiceUnavailable unavailable:
                SetState(State with
                {
                    DeleteState = new DeleteResolutionState.Refused(
                        unavailable.Reference is { } r
                            ? $"Service unavailable while deleting (ref: {r.Value})."
                            : "Service unavailable while deleting.")
                });
                break;
        }
    }

    public async Task CheckDeleteStatusAsync(CancellationToken ct = default)
    {
        if (State.DeleteState is not DeleteResolutionState.UnknownOutcome unknown)
        {
            return;
        }

        SetState(State with { DeleteState = new DeleteResolutionState.InProgress() });

        var status = await _service.CheckDeleteStatusAsync(unknown.Id, ct);
        switch (status)
        {
            case ProjectDeleteStatusOutcome.ConfirmedDeleted deleted:
                await ApplyConfirmedDeletionAsync(deleted.Id, ct);
                break;

            case ProjectDeleteStatusOutcome.StillExists exists:
                SetState(State with
                {
                    Projects = ReplaceProject(State.Projects, exists.Project),
                    DeleteState = new DeleteResolutionState.Refused(
                        "Status check confirmed the project was not deleted. Your draft is preserved.")
                });
                break;

            case ProjectDeleteStatusOutcome.StillUnknown stillUnknown:
                SetState(State with
                {
                    DeleteState = new DeleteResolutionState.UnknownOutcome(unknown.Id, stillUnknown.Reference)
                });
                break;
        }
    }

    public void ApplyRemoteUpdate(ProjectRecord incoming)
    {
        var existing = State.Projects.FirstOrDefault(p => p.Id == incoming.Id);
        if (existing is not null && incoming.Revision <= existing.Revision)
        {
            return;
        }

        var updatedList = ReplaceProject(State.Projects, incoming);
        if (State.ActiveProjectId != incoming.Id)
        {
            SetState(State with { Projects = updatedList });
            return;
        }

        if (incoming.Revision <= State.ActiveRevision)
        {
            return;
        }

        SetState(State with
        {
            Projects = updatedList,
            ActiveRevision = incoming.Revision,
            DraftName = State.HasUnsavedChanges ? State.DraftName : incoming.Name.Value,
            DraftDueDate = State.HasUnsavedChanges
                ? State.DraftDueDate
                : incoming.DueDate.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture)
        });
    }

    public void ApplyRemoteDeletion(ProjectId deletedId)
    {
        var index = -1;
        for (var i = 0; i < State.Projects.Count; i++)
        {
            if (State.Projects[i].Id == deletedId)
            {
                index = i;
                break;
            }
        }

        if (index < 0)
        {
            return;
        }

        var remaining = State.Projects.Where(p => p.Id != deletedId).ToList();
        if (State.ActiveProjectId != deletedId)
        {
            SetState(State with { Projects = remaining });
            return;
        }

        ProjectFocusTarget fallback = remaining.Count > 0
            ? new ProjectFocusTarget.ListItem(remaining[Math.Min(index, remaining.Count - 1)].Id)
            : new ProjectFocusTarget.ListHeader();

        SetState(State with
        {
            CurrentRoute = new AppRoute.ProjectList(),
            Projects = remaining,
            ActiveProjectId = null,
            ActiveRevision = 0,
            DraftName = string.Empty,
            DraftDueDate = string.Empty,
            HasUnsavedChanges = false,
            DeleteState = new DeleteResolutionState.Idle(),
            FocusRequest = NextFocus(fallback)
        });
    }

    public async Task RequestNavigationAsync(AppRoute destination, CancellationToken ct = default)
    {
        if (State.HasUnsavedChanges)
        {
            SetState(State with { PendingNavigationTarget = destination });
            return;
        }

        await _navigation.NavigateAsync(destination, ct);
        OpenRoute(new NavigationParseResult.Matched(destination));
    }

    public async Task HandleUnsavedChangesAsync(UnsavedChangesOutcome outcome, CancellationToken ct = default)
    {
        if (State.PendingNavigationTarget is not { } target)
        {
            return;
        }

        if (outcome == UnsavedChangesOutcome.Stay)
        {
            SetState(State with
            {
                PendingNavigationTarget = null,
                FocusRequest = NextFocus(new ProjectFocusTarget.Field(ProjectFieldId.Name))
            });
            return;
        }

        SetState(State with { PendingNavigationTarget = null, HasUnsavedChanges = false });
        await _navigation.NavigateAsync(target, ct);
        OpenRoute(new NavigationParseResult.Matched(target));
    }

    private async Task ApplyConfirmedDeletionAsync(ProjectId deletedId, CancellationToken ct)
    {
        var remaining = State.Projects.Where(p => p.Id != deletedId).ToList();
        if (State.ActiveProjectId == deletedId)
        {
            var listRoute = new AppRoute.ProjectList();
            await _navigation.NavigateAsync(listRoute, ct);
            SetState(State with
            {
                CurrentRoute = listRoute,
                Projects = remaining,
                ActiveProjectId = null,
                ActiveRevision = 0,
                DraftName = string.Empty,
                DraftDueDate = string.Empty,
                HasUnsavedChanges = false,
                DeleteState = new DeleteResolutionState.Idle(),
                FocusRequest = NextFocus(new ProjectFocusTarget.ListHeader())
            });
            return;
        }

        SetState(State with
        {
            Projects = remaining,
            DeleteState = new DeleteResolutionState.Idle()
        });
    }

    private ProjectRecord? GetActiveSavedProject() =>
        State.ActiveProjectId is { } id
            ? State.Projects.FirstOrDefault(p => p.Id == id)
            : null;

    private FocusRequest<ProjectFocusTarget> NextFocus(ProjectFocusTarget target) =>
        new(++_focusSequence, target);

    private void SetState(ProjectEditorState next)
    {
        State = next;
        StateChanged?.Invoke();
    }

    private static bool TryParseIsoDate(string raw, out DateOnly parsed) =>
        DateOnly.TryParseExact(raw.Trim(), "yyyy-MM-dd", CultureInfo.InvariantCulture, DateTimeStyles.None, out parsed);

    private static List<ProjectRecord> ReplaceProject(IReadOnlyList<ProjectRecord> projects, ProjectRecord updated)
    {
        var list = projects.ToList();
        var index = list.FindIndex(p => p.Id == updated.Id);
        if (index >= 0)
        {
            list[index] = updated;
        }
        else
        {
            list.Add(updated);
        }

        return list;
    }
}
