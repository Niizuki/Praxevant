using Tsui.Contracts;
using Xunit;

namespace Tsui.ProjectEditor.Tests;

public sealed class ContractsTests
{
    [Theory]
    [InlineData(null)]
    [InlineData("")]
    [InlineData("   ")]
    [InlineData("a/b")]
    [InlineData("a?x=1")]
    [InlineData("a#frag")]
    public void ProjectId_TryCreate_RejectsInvalidValues(string? raw)
    {
        Assert.False(ProjectId.TryCreate(raw, out _));
    }

    [Fact]
    public void ProjectId_And_NonEmptyText_TrimValidInputs()
    {
        Assert.True(ProjectId.TryCreate(" alpha-1 ", out var id));
        Assert.Equal("alpha-1", id.Value);

        Assert.True(NonEmptyText.TryCreate("  Alpha Project  ", out var text));
        Assert.Equal("Alpha Project", text.Value);
        Assert.False(NonEmptyText.TryCreate(" \t\n ", out _));
    }

    [Fact]
    public void NavigationRouteCodec_ParsesAndFormatsValidRoutes()
    {
        var list = Assert.IsType<NavigationParseResult.Matched>(NavigationRouteCodec.Parse("/projects"));
        Assert.IsType<AppRoute.ProjectList>(list.Route);
        Assert.Equal("/projects", NavigationRouteCodec.Format(list.Route));

        var detail = Assert.IsType<NavigationParseResult.Matched>(
            NavigationRouteCodec.Parse("/projects/alpha-1?section=settings"));
        var typedDetail = Assert.IsType<AppRoute.ProjectDetail>(detail.Route);
        Assert.Equal("alpha-1", typedDetail.Id.Value);
        Assert.Equal(EditorSection.Settings, typedDetail.Section);
        Assert.Equal("/projects/alpha-1?section=settings", NavigationRouteCodec.Format(typedDetail));
    }

    [Theory]
    [InlineData("/projects?section=overview")]
    [InlineData("/projects/alpha-1?section=unknown")]
    [InlineData("/projects/alpha-1/extra")]
    [InlineData("/unknown/alpha-1")]
    public void NavigationRouteCodec_MapsMalformedRoutesToInvalidRoute(string raw)
    {
        var result = Assert.IsType<NavigationParseResult.InvalidRoute>(NavigationRouteCodec.Parse(raw));
        Assert.Equal(raw, result.RawLocation);
    }
}
