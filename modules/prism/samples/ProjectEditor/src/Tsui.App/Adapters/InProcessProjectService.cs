using Tsui.Contracts;

namespace Tsui.App.Adapters;

public sealed class InProcessProjectService : IProjectService
{
    private readonly Lock _gate = new();
    private readonly List<ProjectRecord> _projects;

    public InProcessProjectService()
    {
        ProjectId.TryCreate("alpha", out var alphaId);
        ProjectId.TryCreate("beta", out var betaId);
        ProjectId.TryCreate("timeout-demo", out var demoId);

        NonEmptyText.TryCreate("Apollo Launch", out var alphaName);
        NonEmptyText.TryCreate("Beacon Redesign", out var betaName);
        NonEmptyText.TryCreate("Timeout Recovery Demo", out var demoName);

        _projects =
        [
            new ProjectRecord(alphaId, alphaName, new DateOnly(2026, 9, 15), 1),
            new ProjectRecord(betaId, betaName, new DateOnly(2026, 10, 1), 1),
            new ProjectRecord(demoId, demoName, new DateOnly(2026, 11, 20), 1)
        ];
    }

    public IReadOnlyList<ProjectRecord> Snapshot()
    {
        lock (_gate)
        {
            return [.. _projects];
        }
    }

    public Task<ProjectSaveOutcome> SaveAsync(ProjectSaveRequest request, CancellationToken ct = default)
    {
        lock (_gate)
        {
            var index = _projects.FindIndex(p => p.Id == request.Id);
            if (index < 0)
            {
                return Task.FromResult<ProjectSaveOutcome>(new ProjectSaveOutcome.Forbidden());
            }

            var conflict = _projects.Any(p =>
                p.Id != request.Id &&
                string.Equals(p.Name.Value, request.Name.Value, StringComparison.OrdinalIgnoreCase));

            if (conflict)
            {
                return Task.FromResult<ProjectSaveOutcome>(new ProjectSaveOutcome.NameConflict(request.Name));
            }

            var updated = _projects[index] with
            {
                Name = request.Name,
                DueDate = request.DueDate,
                Revision = _projects[index].Revision + 1
            };
            _projects[index] = updated;

            return Task.FromResult<ProjectSaveOutcome>(new ProjectSaveOutcome.Saved(updated));
        }
    }

    public Task<ProjectDeleteOutcome> DeleteAsync(ProjectId id, CancellationToken ct = default)
    {
        lock (_gate)
        {
            if (string.Equals(id.Value, "timeout-demo", StringComparison.OrdinalIgnoreCase))
            {
                _projects.RemoveAll(p => p.Id == id);
                return Task.FromResult<ProjectDeleteOutcome>(
                    new ProjectDeleteOutcome.UnknownCompletion(new DiagnosticReference("SIM-408-DEMO")));
            }

            var removed = _projects.RemoveAll(p => p.Id == id);
            return Task.FromResult<ProjectDeleteOutcome>(
                removed > 0
                    ? new ProjectDeleteOutcome.Deleted(id)
                    : new ProjectDeleteOutcome.Forbidden());
        }
    }

    public Task<ProjectDeleteStatusOutcome> CheckDeleteStatusAsync(ProjectId id, CancellationToken ct = default)
    {
        lock (_gate)
        {
            var existing = _projects.FirstOrDefault(p => p.Id == id);
            return Task.FromResult<ProjectDeleteStatusOutcome>(
                existing is not null
                    ? new ProjectDeleteStatusOutcome.StillExists(existing)
                    : new ProjectDeleteStatusOutcome.ConfirmedDeleted(id));
        }
    }
}
