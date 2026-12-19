namespace Tsui.Contracts;

public sealed record ProjectRecord(
    ProjectId Id,
    NonEmptyText Name,
    DateOnly DueDate,
    long Revision);

public sealed record ProjectSaveRequest(
    ProjectId Id,
    NonEmptyText Name,
    DateOnly DueDate);

public abstract record ProjectSaveOutcome
{
    private ProjectSaveOutcome() { }

    public sealed record Saved(ProjectRecord Project) : ProjectSaveOutcome;
    public sealed record NameConflict(NonEmptyText ConflictingName) : ProjectSaveOutcome;
    public sealed record Forbidden : ProjectSaveOutcome;
    public sealed record ServiceUnavailable(DiagnosticReference? Reference) : ProjectSaveOutcome;
}

public abstract record ProjectDeleteOutcome
{
    private ProjectDeleteOutcome() { }

    public sealed record Deleted(ProjectId Id) : ProjectDeleteOutcome;
    public sealed record Forbidden : ProjectDeleteOutcome;
    public sealed record UnknownCompletion(DiagnosticReference? Reference) : ProjectDeleteOutcome;
    public sealed record ServiceUnavailable(DiagnosticReference? Reference) : ProjectDeleteOutcome;
}

public abstract record ProjectDeleteStatusOutcome
{
    private ProjectDeleteStatusOutcome() { }

    public sealed record ConfirmedDeleted(ProjectId Id) : ProjectDeleteStatusOutcome;
    public sealed record StillExists(ProjectRecord Project) : ProjectDeleteStatusOutcome;
    public sealed record StillUnknown(DiagnosticReference? Reference) : ProjectDeleteStatusOutcome;
}

public interface IProjectService
{
    Task<ProjectSaveOutcome> SaveAsync(ProjectSaveRequest request, CancellationToken ct = default);
    Task<ProjectDeleteOutcome> DeleteAsync(ProjectId id, CancellationToken ct = default);
    Task<ProjectDeleteStatusOutcome> CheckDeleteStatusAsync(ProjectId id, CancellationToken ct = default);
}
