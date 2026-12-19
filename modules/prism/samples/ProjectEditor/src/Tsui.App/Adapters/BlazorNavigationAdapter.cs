using Microsoft.AspNetCore.Components;
using Tsui.Contracts;

namespace Tsui.App.Adapters;

/// <summary>
/// Isolates Blazor's NavigationManager behind INavigationAdapter (TSUI-13).
/// </summary>
public sealed class BlazorNavigationAdapter(NavigationManager navigationManager) : INavigationAdapter
{
    public NavigationParseResult Parse(string rawLocation) =>
        NavigationRouteCodec.Parse(rawLocation);

    public string Format(AppRoute route) =>
        NavigationRouteCodec.Format(route);

    public NavigationParseResult ParseCurrent() =>
        Parse("/" + navigationManager.ToBaseRelativePath(navigationManager.Uri));

    public ValueTask NavigateAsync(AppRoute route, CancellationToken ct = default)
    {
        navigationManager.NavigateTo(Format(route));
        return ValueTask.CompletedTask;
    }
}
