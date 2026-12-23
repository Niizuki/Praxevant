using Tsui.Contracts;

namespace Tsui.Presentation;

public enum ProjectFieldId
{
    Name,
    DueDate
}

public abstract record ProjectFocusTarget
{
    private ProjectFocusTarget() { }

    public sealed record Field(ProjectFieldId Id) : ProjectFocusTarget;
    public sealed record ListItem(ProjectId Id) : ProjectFocusTarget;
    public sealed record ListHeader : ProjectFocusTarget;
    public sealed record DeleteAction : ProjectFocusTarget;
    public sealed record RecoveryAction : ProjectFocusTarget;
}

public sealed record FocusRequest<TTarget>(long Sequence, TTarget Target);
