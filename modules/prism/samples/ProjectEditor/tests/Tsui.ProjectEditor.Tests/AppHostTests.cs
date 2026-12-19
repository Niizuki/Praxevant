using System.Net;
using Microsoft.AspNetCore.DataProtection;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.Extensions.DependencyInjection;
using Xunit;

namespace Tsui.ProjectEditor.Tests;

public sealed class AppHostTests : IClassFixture<AppHostTests.ProductionAppFactory>
{
    private readonly ProductionAppFactory _factory;

    public AppHostTests(ProductionAppFactory factory) => _factory = factory;

    [Fact]
    public async Task HomePage_RendersInteractiveRootAndStaticAssetLinks_InProduction()
    {
        using var client = _factory.CreateClient();
        var response = await client.GetAsync("/");
        var html = await response.Content.ReadAsStringAsync();

        Assert.Equal(HttpStatusCode.OK, response.StatusCode);
        Assert.Contains("tsui-foundation", html);
        Assert.Contains("blazor.web", html);
        Assert.Contains("Timeout Recovery Demo", html);
    }

    [Fact]
    public async Task FoundationStylesheet_IsServedWithCssContentType_InProduction()
    {
        using var client = _factory.CreateClient();
        var response = await client.GetAsync("/_content/Tsui.UiSystem/tsui-foundation.css");
        var css = await response.Content.ReadAsStringAsync();

        Assert.Equal(HttpStatusCode.OK, response.StatusCode);
        Assert.Equal("text/css", response.Content.Headers.ContentType?.MediaType);
        Assert.Contains(".tsui-split", css);
        Assert.Contains(".tsui-btn--destructive", css);
    }

    [Fact]
    public async Task BlazorWebScript_IsServed_InProduction()
    {
        using var client = _factory.CreateClient();
        var response = await client.GetAsync("/_framework/blazor.web.js");
        var script = await response.Content.ReadAsStringAsync();

        Assert.Equal(HttpStatusCode.OK, response.StatusCode);
        Assert.Contains("javascript", response.Content.Headers.ContentType?.MediaType, StringComparison.OrdinalIgnoreCase);
        Assert.False(string.IsNullOrWhiteSpace(script));
    }

    public sealed class ProductionAppFactory : WebApplicationFactory<Program>
    {
        protected override void ConfigureWebHost(IWebHostBuilder builder) =>
            builder.UseEnvironment("Production")
                .ConfigureServices(services => services.AddDataProtection().UseEphemeralDataProtectionProvider());
    }
}
