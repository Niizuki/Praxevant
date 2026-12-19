namespace Tsui.Contracts;

public enum EditorSection
{
    Overview,
    Settings
}

public abstract record AppRoute
{
    private AppRoute() { }

    public sealed record ProjectList : AppRoute;
    public sealed record ProjectDetail(ProjectId Id, EditorSection Section = EditorSection.Overview) : AppRoute;
}

public abstract record NavigationParseResult
{
    private NavigationParseResult() { }

    public sealed record Matched(AppRoute Route) : NavigationParseResult;
    public sealed record InvalidRoute(string RawLocation) : NavigationParseResult;
}

/// <summary>
/// Pure route parser/formatter used by platform navigation adapters (TSUI-01, TSUI-13).
/// </summary>
public static class NavigationRouteCodec
{
    public static NavigationParseResult Parse(string? rawLocation)
    {
        var raw = rawLocation?.Trim() ?? string.Empty;
        if (string.IsNullOrEmpty(raw))
        {
            return new NavigationParseResult.Matched(new AppRoute.ProjectList());
        }

        var parts = raw.Split('?', 2);
        var path = parts[0].Trim('/');

        if (string.IsNullOrEmpty(path) || string.Equals(path, "projects", StringComparison.OrdinalIgnoreCase))
        {
            return parts.Length == 1
                ? new NavigationParseResult.Matched(new AppRoute.ProjectList())
                : new NavigationParseResult.InvalidRoute(raw);
        }

        var segments = path.Split('/');
        if (segments.Length != 2 || !string.Equals(segments[0], "projects", StringComparison.OrdinalIgnoreCase))
        {
            return new NavigationParseResult.InvalidRoute(raw);
        }

        if (!ProjectId.TryCreate(Uri.UnescapeDataString(segments[1]), out var projectId))
        {
            return new NavigationParseResult.InvalidRoute(raw);
        }

        var section = EditorSection.Overview;
        if (parts.Length == 2 && !string.IsNullOrEmpty(parts[1]))
        {
            if (!TryParseSection(parts[1], out section))
            {
                return new NavigationParseResult.InvalidRoute(raw);
            }
        }

        return new NavigationParseResult.Matched(new AppRoute.ProjectDetail(projectId, section));
    }

    public static string Format(AppRoute route) => route switch
    {
        AppRoute.ProjectList => "/projects",
        AppRoute.ProjectDetail detail when detail.Section == EditorSection.Overview
            => $"/projects/{Uri.EscapeDataString(detail.Id.Value)}",
        AppRoute.ProjectDetail detail
            => $"/projects/{Uri.EscapeDataString(detail.Id.Value)}?section={detail.Section.ToString().ToLowerInvariant()}",
        _ => "/projects"
    };

    private static bool TryParseSection(string query, out EditorSection section)
    {
        section = EditorSection.Overview;
        var pairs = query.Split('&', StringSplitOptions.RemoveEmptyEntries);
        if (pairs.Length != 1)
        {
            return false;
        }

        var kv = pairs[0].Split('=', 2);
        if (kv.Length != 2 || !string.Equals(kv[0], "section", StringComparison.OrdinalIgnoreCase))
        {
            return false;
        }

        return Enum.TryParse(kv[1], ignoreCase: true, out section) && Enum.IsDefined(section);
    }
}

public interface INavigationAdapter
{
    NavigationParseResult Parse(string rawLocation);
    string Format(AppRoute route);
    ValueTask NavigateAsync(AppRoute route, CancellationToken ct = default);
}
