using Microsoft.AspNetCore.Components;

namespace Tsui.UiSystem;

/// <summary>
/// Non-empty trimmed UI label or accessible name required by UI contracts (TSUI-01, TSUI-08).
/// </summary>
public readonly record struct UiText
{
    public string Value { get; }

    private UiText(string value) => Value = value;

    public static bool TryCreate(string? raw, out UiText text)
    {
        if (string.IsNullOrWhiteSpace(raw))
        {
            text = default;
            return false;
        }

        text = new UiText(raw.Trim());
        return true;
    }

    public static UiText Create(string raw) =>
        TryCreate(raw, out var text)
            ? text
            : throw new ArgumentException("UI text must not be null or whitespace.", nameof(raw));

    public override string ToString() => Value ?? string.Empty;
}

public enum IconRole
{
    Delete,
    Save,
    Back,
    Close,
    Warning
}

public enum ActionIntent
{
    Primary,
    Secondary,
    Destructive
}

public enum StatusSeverity
{
    Info,
    Warning,
    Error
}

public enum LayoutDirection
{
    Vertical,
    Horizontal
}

public enum StackGap
{
    Tight,
    Standard,
    Relaxed
}

public enum TextTone
{
    Default,
    Muted,
    Danger
}

public enum UiConfirmationResult
{
    Confirmed,
    Dismissed
}

public enum UiUnsavedResult
{
    Stay,
    Discard
}

/// <summary>
/// Foundation-bounded split-pane ratio in [0.2, 0.8] (TSUI-07).
/// </summary>
public readonly record struct SplitFraction
{
    public const double Min = 0.2;
    public const double Max = 0.8;

    public double Value { get; }

    private SplitFraction(double value) => Value = value;

    public static SplitFraction Default => new(0.35);

    public static bool TryCreate(double raw, out SplitFraction fraction)
    {
        if (double.IsNaN(raw) || double.IsInfinity(raw) || raw < Min || raw > Max)
        {
            fraction = default;
            return false;
        }

        fraction = new SplitFraction(raw);
        return true;
    }
}

/// <summary>
/// Mutually exclusive button content shapes enforcing accessible labels on icon-only buttons (TSUI-04, TSUI-08).
/// </summary>
public abstract record ButtonContent
{
    private ButtonContent() { }

    public sealed record LabelOnly(UiText Text) : ButtonContent;
    public sealed record IconWithLabel(IconRole Icon, UiText Text) : ButtonContent;
    public sealed record IconOnly(IconRole Icon, UiText AccessibleLabel) : ButtonContent;
}

public interface IFocusDriver
{
    ValueTask FocusElementAsync(ElementReference element);
}

public sealed class ElementFocusDriver : IFocusDriver
{
    public ValueTask FocusElementAsync(ElementReference element) => element.FocusAsync();
}

public interface ITsuiFocusRegistry
{
    void Register(object key, ElementReference element);
    void Unregister(object key);

    /// <summary>
    /// Keeps focus out of the page behind a dialog until <see cref="DialogClosed"/>.
    /// </summary>
    void DialogOpened();

    /// <summary>
    /// Frees the page and focuses the control with this key, unless presentation requested another target.
    /// </summary>
    void DialogClosed(object? returnFocusKey);
}

/// <summary>
/// Tracks registration of a semantic focus anchor with the nearest focus host.
/// </summary>
public sealed class TsuiFocusAnchor
{
    private object? _registeredKey;

    public void Sync(ITsuiFocusRegistry? registry, object? focusKey, ElementReference element)
    {
        if (registry is null)
        {
            return;
        }

        if (_registeredKey is not null && !Equals(_registeredKey, focusKey))
        {
            registry.Unregister(_registeredKey);
            _registeredKey = null;
        }

        if (focusKey is not null)
        {
            registry.Register(focusKey, element);
            _registeredKey = focusKey;
        }
    }

    public void Clear(ITsuiFocusRegistry? registry)
    {
        if (registry is not null && _registeredKey is not null)
        {
            registry.Unregister(_registeredKey);
            _registeredKey = null;
        }
    }
}
