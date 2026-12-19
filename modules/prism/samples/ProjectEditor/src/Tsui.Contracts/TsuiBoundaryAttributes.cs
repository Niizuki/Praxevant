namespace Tsui.Contracts;

/// <summary>
/// Identifies which logical TSUI area an assembly belongs to for automated boundary checks.
/// </summary>
public enum TsuiLogicalArea
{
    Contracts,
    Presentation,
    UiSystem,
    Composition,
    TransportAdapter
}

/// <summary>
/// Declares the logical TSUI boundary enforced for an assembly.
/// </summary>
[AttributeUsage(AttributeTargets.Assembly)]
public sealed class TsuiLogicalAreaAttribute(TsuiLogicalArea area) : Attribute
{
    public TsuiLogicalArea Area { get; } = area;
}
