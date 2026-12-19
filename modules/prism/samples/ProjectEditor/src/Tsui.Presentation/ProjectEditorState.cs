using Tsui.Contracts;

namespace Tsui.Presentation;

public enum ConfirmationOutcome
{
    Confirmed,
    Dismissed
}

public enum UnsavedChangesOutcome
{
    Stay,
    Discard
}

public abstract record DeleteResolutionState
{
    private DeleteResolutionState() { }

    public sealed record Idle : DeleteResolutionState;
    public sealed record PendingConfirmation(ProjectId Id, string ProjectName, bool HasUnsavedChanges) : DeleteResolutionState;
    public sealed record InProgress : DeleteResolutionState;
    public sealed record UnknownOutcome(ProjectId Id, DiagnosticReference? Reference) : DeleteResolutionState;
    public sealed record Refused(string Message) : DeleteResolutionState;
}

public sealed record ProjectEditorState(
    AppRoute CurrentRoute,
    IReadOnlyList<ProjectRecord> Projects,
    ProjectId? ActiveProjectId,
    long ActiveRevision,
    string DraftName,
    string DraftDueDate,
    string? NameValidationError,
    string? DateValidationError,
    bool HasUnsavedChanges,
    bool IsSaving,
    string? SaveError,
    DiagnosticReference? SaveDiagnosticReference,
    DeleteResolutionState DeleteState,
    AppRoute? PendingNavigationTarget,
    string? InvalidRouteLocation,
    FocusRequest<ProjectFocusTarget>? FocusRequest);
