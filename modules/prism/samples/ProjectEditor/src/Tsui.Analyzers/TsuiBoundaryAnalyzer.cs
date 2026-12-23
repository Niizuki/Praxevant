using System;
using System.Collections.Immutable;
using System.Linq;
using System.Text.RegularExpressions;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.Diagnostics;
using Microsoft.CodeAnalysis.Operations;

namespace Tsui.Analyzers;

[DiagnosticAnalyzer(LanguageNames.CSharp)]
public sealed class TsuiBoundaryAnalyzer : DiagnosticAnalyzer
{
    public const string PrimitiveOwnershipId = "TSUI003";
    public const string ConsumerStylingId = "TSUI005";
    public const string TransportLeakageId = "TSUI013";

    private static readonly Regex HtmlTagRegex = new(@"<([a-zA-Z][a-zA-Z0-9-]*)(\s|>|/)", RegexOptions.Compiled);

    private static readonly DiagnosticDescriptor PrimitiveOwnershipRule = new(
        id: PrimitiveOwnershipId,
        title: "Consumer composition must not render raw HTML/native elements",
        messageFormat: "TSUI-03 violation: Composition cannot use raw element '{0}'. Use an approved TSUI primitive instead.",
        category: "TSUI.Boundaries",
        defaultSeverity: DiagnosticSeverity.Error,
        isEnabledByDefault: true);

    private static readonly DiagnosticDescriptor ConsumerStylingRule = new(
        id: ConsumerStylingId,
        title: "Consumer composition must not pass raw style, class, or splat attributes",
        messageFormat: "TSUI-05 violation: Composition cannot use '{0}' to customize styling or pass arbitrary attributes",
        category: "TSUI.Boundaries",
        defaultSeverity: DiagnosticSeverity.Error,
        isEnabledByDefault: true);

    private static readonly DiagnosticDescriptor TransportLeakageRule = new(
        id: TransportLeakageId,
        title: "Presentation logic must remain independent of HTTP transport and UI router APIs",
        messageFormat: "TSUI-13 violation: Presentation cannot reference '{0}'. Move HTTP/router details behind an adapter boundary.",
        category: "TSUI.Boundaries",
        defaultSeverity: DiagnosticSeverity.Error,
        isEnabledByDefault: true);

    public override ImmutableArray<DiagnosticDescriptor> SupportedDiagnostics =>
        ImmutableArray.Create(PrimitiveOwnershipRule, ConsumerStylingRule, TransportLeakageRule);

    public override void Initialize(AnalysisContext context)
    {
        context.ConfigureGeneratedCodeAnalysis(
            GeneratedCodeAnalysisFlags.Analyze | GeneratedCodeAnalysisFlags.ReportDiagnostics);
        context.EnableConcurrentExecution();

        context.RegisterCompilationStartAction(startContext =>
        {
            if (!TryGetLogicalArea(startContext.Compilation.Assembly, out var area))
            {
                return;
            }

            if (string.Equals(area, "Composition", StringComparison.Ordinal))
            {
                startContext.RegisterOperationAction(AnalyzeCompositionInvocation, OperationKind.Invocation);
            }
            else if (string.Equals(area, "Presentation", StringComparison.Ordinal))
            {
                startContext.RegisterSyntaxNodeAction(
                    AnalyzePresentationTypeReference,
                    SyntaxKind.IdentifierName,
                    SyntaxKind.GenericName);
            }
        });
    }

    private static void AnalyzeCompositionInvocation(OperationAnalysisContext context)
    {
        if (context.Operation is not IInvocationOperation invocation)
        {
            return;
        }

        var targetMethod = invocation.TargetMethod;
        var containingType = targetMethod.ContainingType?.ToDisplayString();
        if (!string.Equals(containingType, "Microsoft.AspNetCore.Components.Rendering.RenderTreeBuilder", StringComparison.Ordinal))
        {
            return;
        }

        if (string.Equals(targetMethod.Name, "OpenElement", StringComparison.Ordinal))
        {
            var elementName = invocation.Arguments.Length >= 2 &&
                              invocation.Arguments[1].Value.ConstantValue is { HasValue: true, Value: string s }
                ? s
                : "<element>";

            context.ReportDiagnostic(Diagnostic.Create(
                PrimitiveOwnershipRule,
                invocation.Syntax.GetLocation(),
                elementName));
            return;
        }

        if (string.Equals(targetMethod.Name, "AddMarkupContent", StringComparison.Ordinal))
        {
            if (invocation.Arguments.Length >= 2)
            {
                ReportRawMarkup(context, invocation, invocation.Arguments[1].Value);
            }

            return;
        }

        // Razor compiles @((MarkupString)"<button>") to AddContent. Its other overloads encode text or render fragments.
        if (string.Equals(targetMethod.Name, "AddContent", StringComparison.Ordinal))
        {
            var content = invocation.Arguments.FirstOrDefault(a => IsMarkupString(a.Parameter?.Type));
            if (content is not null)
            {
                ReportRawMarkup(context, invocation, UnwrapMarkupString(content.Value));
            }

            return;
        }

        if (string.Equals(targetMethod.Name, "AddMultipleAttributes", StringComparison.Ordinal))
        {
            context.ReportDiagnostic(Diagnostic.Create(
                ConsumerStylingRule,
                invocation.Syntax.GetLocation(),
                "@attributes"));
            return;
        }

        if ((string.Equals(targetMethod.Name, "AddAttribute", StringComparison.Ordinal) ||
             string.Equals(targetMethod.Name, "AddComponentParameter", StringComparison.Ordinal)) &&
            invocation.Arguments.Length >= 2)
        {
            if (invocation.Arguments[1].Value.ConstantValue is { HasValue: true, Value: string attrName })
            {
                if (string.Equals(attrName, "style", StringComparison.OrdinalIgnoreCase) ||
                    string.Equals(attrName, "class", StringComparison.OrdinalIgnoreCase))
                {
                    context.ReportDiagnostic(Diagnostic.Create(
                        ConsumerStylingRule,
                        invocation.Syntax.GetLocation(),
                        attrName));
                }
            }
            else
            {
                context.ReportDiagnostic(Diagnostic.Create(
                    ConsumerStylingRule,
                    invocation.Syntax.GetLocation(),
                    "<dynamic attribute>"));
            }
        }
    }

    /// <summary>
    /// Reports markup that contains a tag, and markup whose text is not known at compile time.
    /// </summary>
    private static void ReportRawMarkup(
        OperationAnalysisContext context,
        IInvocationOperation invocation,
        IOperation markupText)
    {
        var element = "MarkupString";
        if (markupText.ConstantValue is { HasValue: true, Value: string markup })
        {
            var match = HtmlTagRegex.Match(markup);
            if (!match.Success)
            {
                return;
            }

            element = match.Groups[1].Value;
        }

        context.ReportDiagnostic(Diagnostic.Create(
            PrimitiveOwnershipRule,
            invocation.Syntax.GetLocation(),
            element));
    }

    private static bool IsMarkupString(ITypeSymbol? type)
    {
        if (type is INamedTypeSymbol { OriginalDefinition.SpecialType: SpecialType.System_Nullable_T } nullable)
        {
            type = nullable.TypeArguments[0];
        }

        return string.Equals(
            type?.ToDisplayString(),
            "Microsoft.AspNetCore.Components.MarkupString",
            StringComparison.Ordinal);
    }

    /// <summary>
    /// Returns the text inside casts to MarkupString and calls to its constructor.
    /// </summary>
    private static IOperation UnwrapMarkupString(IOperation value)
    {
        while (true)
        {
            switch (value)
            {
                case IConversionOperation conversion:
                    value = conversion.Operand;
                    break;
                case IObjectCreationOperation { Arguments.Length: 1 } creation when IsMarkupString(creation.Type):
                    value = creation.Arguments[0].Value;
                    break;
                default:
                    return value;
            }
        }
    }

    private static void AnalyzePresentationTypeReference(SyntaxNodeAnalysisContext context)
    {
        var symbol = context.SemanticModel.GetSymbolInfo(context.Node, context.CancellationToken).Symbol;
        if (symbol is not ITypeSymbol typeSymbol)
        {
            return;
        }

        var ns = typeSymbol.ContainingNamespace?.ToDisplayString();
        if (ns is null)
        {
            return;
        }

        if (IsForbiddenPresentationNamespace(ns))
        {
            context.ReportDiagnostic(Diagnostic.Create(
                TransportLeakageRule,
                context.Node.GetLocation(),
                typeSymbol.ToDisplayString(SymbolDisplayFormat.MinimallyQualifiedFormat)));
        }
    }

    private static bool IsForbiddenPresentationNamespace(string ns) =>
        ns.Equals("System.Net.Http", StringComparison.Ordinal) ||
        ns.StartsWith("System.Net.Http.", StringComparison.Ordinal) ||
        ns.Equals("Microsoft.AspNetCore.Components", StringComparison.Ordinal) ||
        ns.StartsWith("Microsoft.AspNetCore.Components.", StringComparison.Ordinal);

    private static bool TryGetLogicalArea(IAssemblySymbol assembly, out string area)
    {
        foreach (var attr in assembly.GetAttributes())
        {
            var attrName = attr.AttributeClass?.ToDisplayString();
            if (string.Equals(attrName, "Tsui.Contracts.TsuiLogicalAreaAttribute", StringComparison.Ordinal) &&
                attr.ConstructorArguments.Length == 1)
            {
                var arg = attr.ConstructorArguments[0];
                if (arg.Type is INamedTypeSymbol enumType && arg.Value is int intVal)
                {
                    var match = enumType.GetMembers()
                        .OfType<IFieldSymbol>()
                        .FirstOrDefault(f => f.HasConstantValue && Equals(f.ConstantValue, intVal));
                    if (match is not null)
                    {
                        area = match.Name;
                        return true;
                    }
                }
            }
            else if (string.Equals(attrName, "System.Reflection.AssemblyMetadataAttribute", StringComparison.Ordinal) &&
                     attr.ConstructorArguments.Length == 2 &&
                     attr.ConstructorArguments[0].Value is string key &&
                     string.Equals(key, "TsuiLogicalArea", StringComparison.Ordinal) &&
                     attr.ConstructorArguments[1].Value is string value)
            {
                area = value;
                return true;
            }
        }

        area = string.Empty;
        return false;
    }
}
