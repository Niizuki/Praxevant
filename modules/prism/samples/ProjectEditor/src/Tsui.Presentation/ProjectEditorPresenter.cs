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
    private readonly Dictionary<ProjectId, DeleteResolutionState> _deleteStates = [];
    private long _focusSequence;
    private long _editSequence;
    private long _lastDraftEdit;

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
        // A refusal has been seen once its project was open, so it does not return with the project.
        if (State.ActiveProjectId is { } leaving
            && State.DeleteState is DeleteResolutionState.Refused
            && !(parseResult is NavigationParseResult.Matched(AppRoute.ProjectDetail opening) && opening.Id == leaving))
        {
            _deleteStates.Remove(leaving);
        }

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
                var replacesView = State.ActiveProjectId is not null || State.InvalidRouteLocation is not null;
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
                    PendingNavigationTarget = null,
                    FocusRequest = replacesView
                        ? NextFocus(new ProjectFocusTarget.ListHeader())
                        : State.FocusRequest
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

                _lastDraftEdit = 0;
                SetState(State with
                {
                    CurrentRoute = detail,
                    InvalidRouteLocation = null,
                    ActiveProjectId = match.Id,
                    ActiveRevision = match.Revision,
                    DraftName = match.Name.Value,
                    DraftDueDate = FormatDate(match.DueDate),
                    NameValidationError = null,
                    DateValidationError = null,
                    HasUnsavedChanges = false,
                    SaveError = null,
                    SaveDiagnosticReference = null,
                    DeleteState = _deleteStates.GetValueOrDefault(match.Id, new DeleteResolutionState.Idle()),
                    PendingNavigationTarget = null,
                    FocusRequest = NextFocus(new ProjectFocusTarget.Field(ProjectFieldId.Name))
                });
                break;
        }
    }

    public void UpdateDraftName(string rawName)
    {
        _lastDraftEdit = ++_editSequence;
        var nameError = NonEmptyText.TryCreate(rawName, out _)
            ? null
            : "Project name is required.";

        SetState(State with
        {
            DraftName = rawName,
            NameValidationError = nameError,
            HasUnsavedChanges = DiffersFrom(GetActiveSavedProject(), rawName, State.DraftDueDate),
            SaveError = null,
            SaveDiagnosticReference = null
        });
    }

    public void UpdateDraftDueDate(string rawDate)
    {
        _lastDraftEdit = ++_editSequence;
        var dateError = TryParseIsoDate(rawDate, out _)
            ? null
            : "Enter a valid date as YYYY-MM-DD.";

        SetState(State with
        {
            DraftDueDate = rawDate,
            DateValidationError = dateError,
            HasUnsavedChanges = DiffersFrom(GetActiveSavedProject(), State.DraftName, rawDate),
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

        var submittedName = State.DraftName;
        var editsAtRequest = _editSequence;
        var outcome = await _service.SaveAsync(new ProjectSaveRequest(activeId, validName, validDate), ct);

        // A failure changed nothing, so it does not concern a project opened since.
        if (outcome is not ProjectSaveOutcome.Saved && State.ActiveProjectId != activeId)
        {
            SetState(State with { IsSaving = false });
            return;
        }

        switch (outcome)
        {
            case ProjectSaveOutcome.Saved saved:
                ApplySaved(saved.Project, editedSinceRequest: _lastDraftEdit > editsAtRequest);
                break;

            case ProjectSaveOutcome.NameConflict conflict when State.DraftName != submittedName:
                SetState(State with
                {
                    IsSaving = false,
                    SaveError = $"Your changes were not saved. A project named '{conflict.ConflictingName}' already exists."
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
        SetDeleteState(
            activeId,
            new DeleteResolutionState.PendingConfirmation(activeId, displayName, State.HasUnsavedChanges));
    }

    public async Task HandleDeleteConfirmationAsync(ConfirmationOutcome outcome, CancellationToken ct = default)
    {
        if (State.DeleteState is not DeleteResolutionState.PendingConfirmation pending)
        {
            return;
        }

        if (outcome == ConfirmationOutcome.Dismissed)
        {
            SetDeleteState(pending.Id, new DeleteResolutionState.Idle());
            return;
        }

        BeginDeleteRequest(pending.Id);

        var result = await _service.DeleteAsync(pending.Id, ct);
        switch (result)
        {
            case ProjectDeleteOutcome.Deleted deleted:
                await ApplyConfirmedDeletionAsync(deleted.Id, ct);
                break;

            case ProjectDeleteOutcome.Forbidden:
                SetDeleteState(pending.Id, new DeleteResolutionState.Refused(
                    "Deletion was refused because permission was revoked." + DraftNote(pending.Id)));
                break;

            case ProjectDeleteOutcome.UnknownCompletion unknown:
                SetDeleteState(pending.Id, new DeleteResolutionState.UnknownOutcome(pending.Id, unknown.Reference));
                break;

            case ProjectDeleteOutcome.ServiceUnavailable unavailable:
                SetDeleteState(pending.Id, new DeleteResolutionState.Refused(
                    unavailable.Reference is { } r
                        ? $"Service unavailable while deleting (ref: {r.Value})."
                        : "Service unavailable while deleting."));
                break;
        }
    }

    public async Task CheckDeleteStatusAsync(CancellationToken ct = default)
    {
        if (State.DeleteState is not DeleteResolutionState.UnknownOutcome unknown)
        {
            return;
        }

        BeginDeleteRequest(unknown.Id);

        var status = await _service.CheckDeleteStatusAsync(unknown.Id, ct);
        switch (status)
        {
            case ProjectDeleteStatusOutcome.ConfirmedDeleted deleted:
                await ApplyConfirmedDeletionAsync(deleted.Id, ct);
                break;

            case ProjectDeleteStatusOutcome.StillExists exists:
                ApplyRemoteUpdate(exists.Project);
                SetDeleteState(unknown.Id, new DeleteResolutionState.Refused(
                    "Status check confirmed the project was not deleted." + DraftNote(unknown.Id)));
                break;

            case ProjectDeleteStatusOutcome.StillUnknown stillUnknown:
                SetDeleteState(unknown.Id, new DeleteResolutionState.UnknownOutcome(unknown.Id, stillUnknown.Reference));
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
                : FormatDate(incoming.DueDate)
        });
    }

    public async Task ApplyRemoteDeletionAsync(ProjectId deletedId, CancellationToken ct = default)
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

        _deleteStates.Remove(deletedId);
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
            PendingNavigationTarget = null,
            FocusRequest = NextFocus(fallback)
        });
        await _navigation.NavigateAsync(new AppRoute.ProjectList(), ct);
    }

    public async Task RequestNavigationAsync(AppRoute destination, CancellationToken ct = default)
    {
        if (State.HasUnsavedChanges)
        {
            SetState(State with
            {
                PendingNavigationTarget = destination,
                // One question at a time: leaving replaces a delete confirmation that was not answered.
                DeleteState = State.DeleteState is DeleteResolutionState.PendingConfirmation
                    ? new DeleteResolutionState.Idle()
                    : State.DeleteState
            });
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
        _deleteStates.Remove(deletedId);
        var remaining = State.Projects.Where(p => p.Id != deletedId).ToList();
        if (State.ActiveProjectId == deletedId)
        {
            // The draft goes first, or the unsaved-changes guard would stop this navigation.
            var listRoute = new AppRoute.ProjectList();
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
                PendingNavigationTarget = null,
                FocusRequest = NextFocus(new ProjectFocusTarget.ListHeader())
            });
            await _navigation.NavigateAsync(listRoute, ct);
            return;
        }

        SetState(State with { Projects = remaining });
    }

    /// <summary>
    /// Records the delete state of one project. It is shown only while that project is open.
    /// </summary>
    private void SetDeleteState(ProjectId id, DeleteResolutionState next)
    {
        if (next is DeleteResolutionState.Idle or DeleteResolutionState.PendingConfirmation)
        {
            _deleteStates.Remove(id);
        }
        else
        {
            _deleteStates[id] = next;
        }

        if (State.ActiveProjectId == id)
        {
            SetState(State with { DeleteState = next });
        }
    }

    /// <summary>
    /// Marks the request as running. The control that started it becomes unavailable, so focus moves to the editor.
    /// </summary>
    private void BeginDeleteRequest(ProjectId id)
    {
        SetDeleteState(id, new DeleteResolutionState.InProgress());
        SetState(State with { FocusRequest = NextFocus(new ProjectFocusTarget.Field(ProjectFieldId.Name)) });
    }

    private string DraftNote(ProjectId id) =>
        State.ActiveProjectId == id ? " Your draft is preserved." : string.Empty;

    /// <summary>
    /// Applies a completed save. A newer record, a deletion and text typed since the request all take precedence.
    /// </summary>
    private void ApplySaved(ProjectRecord saved, bool editedSinceRequest)
    {
        var known = State.Projects.FirstOrDefault(p => p.Id == saved.Id);
        if (known is null)
        {
            SetState(State with { IsSaving = false });
            return;
        }

        var current = saved.Revision >= known.Revision ? saved : known;
        var projects = ReplaceProject(State.Projects, current);
        if (State.ActiveProjectId != saved.Id)
        {
            SetState(State with { Projects = projects, IsSaving = false });
            return;
        }

        var name = editedSinceRequest ? State.DraftName : current.Name.Value;
        var dueDate = editedSinceRequest ? State.DraftDueDate : FormatDate(current.DueDate);
        SetState(State with
        {
            Projects = projects,
            ActiveRevision = current.Revision,
            DraftName = name,
            DraftDueDate = dueDate,
            HasUnsavedChanges = DiffersFrom(current, name, dueDate),
            IsSaving = false,
            SaveError = null,
            SaveDiagnosticReference = null
        });
    }

    private static bool DiffersFrom(ProjectRecord? saved, string draftName, string draftDueDate) =>
        saved is not null &&
        (!string.Equals(draftName, saved.Name.Value, StringComparison.Ordinal) ||
         !string.Equals(draftDueDate, FormatDate(saved.DueDate), StringComparison.Ordinal));

    private static string FormatDate(DateOnly date) =>
        date.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture);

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
