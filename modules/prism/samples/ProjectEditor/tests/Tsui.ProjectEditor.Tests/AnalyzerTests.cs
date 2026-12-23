using System.Collections.Immutable;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.Diagnostics;
using Tsui.Analyzers;
using Tsui.Contracts;
using Xunit;

namespace Tsui.ProjectEditor.Tests;

public sealed class AnalyzerTests
{
    private const string Stubs = """
        namespace Microsoft.AspNetCore.Components
        {
            public sealed class NavigationManager { }
            public struct ElementReference { }
        }

        namespace Microsoft.AspNetCore.Components.Rendering
        {
            public sealed partial class RenderTreeBuilder
            {
                public void OpenElement(int seq, string name) { }
                public void CloseElement() { }
                public void OpenComponent<T>(int seq) { }
                public void CloseComponent() { }
                public void AddAttribute(int seq, string name, object value) { }
                public void AddComponentParameter(int seq, string name, object value) { }
                public void AddMarkupContent(int seq, string markup) { }
                public void AddMultipleAttributes(int seq, System.Collections.Generic.IEnumerable<System.Collections.Generic.KeyValuePair<string, object>> attributes) { }
            }
        }

        namespace System.Net.Http
        {
            public sealed class HttpClient { }
        }
        """;

    // Separate from Stubs because these signatures name a UI type, which the presentation rule reports.
    private const string ContentStubs = """
        namespace Microsoft.AspNetCore.Components
        {
            public readonly struct MarkupString
            {
                public MarkupString(string value) { Value = value; }
                public string Value { get; }
                public static explicit operator MarkupString(string value) => new MarkupString(value);
            }
        }

        namespace Microsoft.AspNetCore.Components.Rendering
        {
            public sealed partial class RenderTreeBuilder
            {
                public void AddContent(int seq, string text) { }
                public void AddContent(int seq, object text) { }
                public void AddContent(int seq, MarkupString markup) { }
                public void AddContent(int seq, MarkupString? markup) { }
            }
        }
        """;

    [Fact]
    public async Task Composition_RejectsRawElementAndStyleAndSplatAttributes()
    {
        const string source = """
            using Tsui.Contracts;
            using Microsoft.AspNetCore.Components.Rendering;

            [assembly: TsuiLogicalArea(TsuiLogicalArea.Composition)]

            public sealed class BadComponent
            {
                public void Build(RenderTreeBuilder builder)
                {
                    builder.OpenElement(0, "button");
                    builder.AddAttribute(1, "class", "btn-danger");
                    builder.AddAttribute(2, "style", "color:red");
                    builder.AddMultipleAttributes(3, null!);
                    builder.CloseElement();
                }
            }
            """;

        var diagnostics = await AnalyzeAsync(source);

        Assert.Contains(diagnostics, d => d.Id == TsuiBoundaryAnalyzer.PrimitiveOwnershipId);
        Assert.Equal(3, diagnostics.Count(d => d.Id == TsuiBoundaryAnalyzer.ConsumerStylingId));
    }

    [Fact]
    public async Task Composition_AllowsOpenComponentWithoutStyleOverrides()
    {
        const string source = """
            using Tsui.Contracts;
            using Microsoft.AspNetCore.Components.Rendering;

            [assembly: TsuiLogicalArea(TsuiLogicalArea.Composition)]

            public sealed class ApprovedButton { }

            public sealed class GoodComponent
            {
                public void Build(RenderTreeBuilder builder)
                {
                    builder.OpenComponent<ApprovedButton>(0);
                    builder.AddAttribute(1, "Label", "Save");
                    builder.CloseComponent();
                }
            }
            """;

        var diagnostics = await AnalyzeAsync(source);
        Assert.Empty(diagnostics);
    }

    [Fact]
    public async Task Composition_RejectsStaticHtmlMarkup_DynamicMarkup_AndComponentStyleParameter()
    {
        const string source = """
            using Tsui.Contracts;
            using Microsoft.AspNetCore.Components.Rendering;

            [assembly: TsuiLogicalArea(TsuiLogicalArea.Composition)]

            public sealed class ApprovedButton { }

            public sealed class BadMarkupComponent
            {
                public void Build(RenderTreeBuilder builder, string dynamicHtml)
                {
                    builder.AddMarkupContent(0, "\n   ");
                    builder.AddMarkupContent(1, "<button>Raw</button>");
                    builder.AddMarkupContent(2, dynamicHtml);
                    builder.OpenComponent<ApprovedButton>(3);
                    builder.AddComponentParameter(4, "style", "color:red");
                    builder.CloseComponent();
                }
            }
            """;

        var diagnostics = await AnalyzeAsync(source);

        Assert.Equal(2, diagnostics.Count(d => d.Id == TsuiBoundaryAnalyzer.PrimitiveOwnershipId));
        Assert.Single(diagnostics, d => d.Id == TsuiBoundaryAnalyzer.ConsumerStylingId);
    }

    [Fact]
    public async Task UiSystem_AllowsRawElementsAndStyles()
    {
        const string source = """
            using Tsui.Contracts;
            using Microsoft.AspNetCore.Components.Rendering;

            [assembly: TsuiLogicalArea(TsuiLogicalArea.UiSystem)]

            public sealed class PrimitiveButton
            {
                public void Build(RenderTreeBuilder builder)
                {
                    builder.OpenElement(0, "button");
                    builder.AddAttribute(1, "class", "tsui-btn");
                    builder.AddAttribute(2, "style", "padding: 8px");
                    builder.CloseElement();
                }
            }
            """;

        var diagnostics = await AnalyzeAsync(source);
        Assert.Empty(diagnostics);
    }

    [Fact]
    public async Task Presentation_RejectsHttpClientAndNavigationManager()
    {
        const string source = """
            using Tsui.Contracts;
            using Microsoft.AspNetCore.Components;
            using System.Net.Http;

            [assembly: TsuiLogicalArea(TsuiLogicalArea.Presentation)]

            public sealed class LeakyPresenter
            {
                private readonly HttpClient _http = new();
                private readonly NavigationManager _nav = new();
            }
            """;

        var diagnostics = await AnalyzeAsync(source);
        Assert.Equal(2, diagnostics.Count(d => d.Id == TsuiBoundaryAnalyzer.TransportLeakageId));
    }

    [Fact]
    public async Task TransportAdapter_AllowsHttpClientAndNavigationManager()
    {
        const string source = """
            using Tsui.Contracts;
            using Microsoft.AspNetCore.Components;
            using System.Net.Http;

            [assembly: TsuiLogicalArea(TsuiLogicalArea.TransportAdapter)]

            public sealed class ValidAdapter
            {
                private readonly HttpClient _http = new();
                private readonly NavigationManager _nav = new();
            }
            """;

        var diagnostics = await AnalyzeAsync(source);
        Assert.Empty(diagnostics);
    }

    [Fact]
    public async Task Composition_RejectsHiddenForms_NullConditional_Cast_MethodReturn_AndInterpolatedMarkup()
    {
        const string source = """
            using Tsui.Contracts;
            using Microsoft.AspNetCore.Components.Rendering;

            [assembly: TsuiLogicalArea(TsuiLogicalArea.Composition)]

            public sealed class HiddenFormComponent
            {
                public void Build(RenderTreeBuilder builder, string label)
                {
                    builder?.OpenElement(0, "div");
                    ((RenderTreeBuilder)builder).AddAttribute(1, "class", "x");
                    builder.AddAttribute(2, GetAttrName(), "color:red");
                    builder.AddComponentParameter(3, GetAttrName(), "color:red");
                    builder.AddMarkupContent(4, GetMarkup());
                    builder.AddMarkupContent(5, $"<span>{label}</span>");
                }

                private static string GetAttrName() => "style";
                private static string GetMarkup() => "<b>raw</b>";
            }
            """;

        var diagnostics = await AnalyzeAsync(source);

        Assert.Equal(3, diagnostics.Count(d => d.Id == TsuiBoundaryAnalyzer.PrimitiveOwnershipId));
        Assert.Equal(3, diagnostics.Count(d => d.Id == TsuiBoundaryAnalyzer.ConsumerStylingId));
    }

    [Fact]
    public async Task Composition_AllowsResemblingForms_Nameof_FormatSpecifiers_AndNonHtmlContent()
    {
        const string source = """
            using Tsui.Contracts;
            using Microsoft.AspNetCore.Components.Rendering;

            [assembly: TsuiLogicalArea(TsuiLogicalArea.Composition)]

            public sealed class ApprovedButton { }

            public sealed class ResemblingFormComponent
            {
                public void Build(RenderTreeBuilder builder, string style, decimal amount)
                {
                    builder.OpenComponent<ApprovedButton>(0);
                    builder.AddAttribute(1, "Label", nameof(style));
                    builder.AddAttribute(2, "Title", $"{amount:0.00} class style");
                    builder.AddAttribute(3, "Notes", string.Format("{0:style}", amount));
                    builder.AddMarkupContent(4, "plain text without tags");
                    builder.CloseComponent();
                }
            }
            """;

        var diagnostics = await AnalyzeAsync(source);
        Assert.Empty(diagnostics);
    }

    [Theory]
    [InlineData("(MarkupString)\"<button>Raw</button>\"", "button")]
    [InlineData("new MarkupString(\"<button>Raw</button>\")", "button")]
    [InlineData("(MarkupString?)new MarkupString(\"<button>Raw</button>\")", "button")]
    [InlineData("(MarkupString)html", "MarkupString")]
    [InlineData("markup", "MarkupString")]
    public async Task Composition_RejectsRawHtmlPassedToAddContentAsMarkupString(string content, string reported)
    {
        var diagnostic = Assert.Single(await AnalyzeAsync(AddContentSource(content), ContentStubs));

        Assert.Equal(TsuiBoundaryAnalyzer.PrimitiveOwnershipId, diagnostic.Id);
        Assert.Contains($"'{reported}'", diagnostic.GetMessage());
    }

    [Theory]
    [InlineData("\"<button>\"")] // a string is encoded, so it renders as text
    [InlineData("(object)html")]
    [InlineData("(MarkupString)\"plain text without tags\"")]
    public async Task Composition_AllowsAddContentThatCannotRenderAnElement(string content) =>
        Assert.Empty(await AnalyzeAsync(AddContentSource(content), ContentStubs));

    private static string AddContentSource(string content) => $$"""
        using Tsui.Contracts;
        using Microsoft.AspNetCore.Components;
        using Microsoft.AspNetCore.Components.Rendering;

        [assembly: TsuiLogicalArea(TsuiLogicalArea.Composition)]

        public sealed class ContentComponent
        {
            public void Build(RenderTreeBuilder builder, string html, MarkupString markup)
            {
                builder.AddContent(0, {{content}});
            }
        }
        """;

    private static async Task<ImmutableArray<Diagnostic>> AnalyzeAsync(string source, params string[] extraStubs)
    {
        var references = AppDomain.CurrentDomain.GetAssemblies()
            .Where(a => !a.IsDynamic && !string.IsNullOrEmpty(a.Location))
            .Select(a => MetadataReference.CreateFromFile(a.Location))
            .Cast<MetadataReference>()
            .Append(MetadataReference.CreateFromFile(typeof(TsuiLogicalArea).Assembly.Location));

        var compilation = CSharpCompilation.Create(
            assemblyName: "AnalyzerTestTarget",
            syntaxTrees:
            [
                CSharpSyntaxTree.ParseText(Stubs),
                CSharpSyntaxTree.ParseText(source),
                .. extraStubs.Select(stub => CSharpSyntaxTree.ParseText(stub))
            ],
            references: references,
            options: new CSharpCompilationOptions(OutputKind.DynamicallyLinkedLibrary));

        var withAnalyzers = compilation.WithAnalyzers([new TsuiBoundaryAnalyzer()]);
        var allDiagnostics = await withAnalyzers.GetAnalyzerDiagnosticsAsync();
        return allDiagnostics;
    }
}
