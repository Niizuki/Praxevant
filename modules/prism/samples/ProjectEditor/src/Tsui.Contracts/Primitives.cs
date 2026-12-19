namespace Tsui.Contracts;

/// <summary>
/// Validated non-empty project identifier (TSUI-01, TSUI-12).
/// </summary>
public readonly record struct ProjectId
{
    public string Value { get; }

    private ProjectId(string value) => Value = value;

    public static bool TryCreate(string? raw, out ProjectId id)
    {
        if (string.IsNullOrWhiteSpace(raw) || raw.Contains('/') || raw.Contains('?') || raw.Contains('#'))
        {
            id = default;
            return false;
        }

        id = new ProjectId(raw.Trim());
        return true;
    }

    public override string ToString() => Value ?? string.Empty;
}

/// <summary>
/// Validated non-empty trimmed text value (TSUI-01).
/// </summary>
public readonly record struct NonEmptyText
{
    public string Value { get; }

    private NonEmptyText(string value) => Value = value;

    public static bool TryCreate(string? raw, out NonEmptyText text)
    {
        if (string.IsNullOrWhiteSpace(raw))
        {
            text = default;
            return false;
        }

        text = new NonEmptyText(raw.Trim());
        return true;
    }

    public override string ToString() => Value ?? string.Empty;
}

/// <summary>
/// Opaque support reference carried on outcomes without workflow inspection (TSUI-13).
/// </summary>
public readonly record struct DiagnosticReference(string Value);
