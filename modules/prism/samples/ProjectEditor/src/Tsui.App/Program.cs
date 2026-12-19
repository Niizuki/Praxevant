using Tsui.App.Adapters;
using Tsui.App.Components;
using Tsui.Contracts;
using Tsui.Presentation;
using Tsui.UiSystem;

var builder = WebApplication.CreateBuilder(args);
builder.WebHost.UseStaticWebAssets();

builder.Services.AddRazorComponents()
    .AddInteractiveServerComponents();

builder.Services.AddSingleton<InProcessProjectService>();
builder.Services.AddSingleton<IProjectService>(sp => sp.GetRequiredService<InProcessProjectService>());
builder.Services.AddScoped<BlazorNavigationAdapter>();
builder.Services.AddScoped<INavigationAdapter>(sp => sp.GetRequiredService<BlazorNavigationAdapter>());
builder.Services.AddScoped<IFocusDriver, ElementFocusDriver>();
builder.Services.AddScoped(sp =>
{
    var store = sp.GetRequiredService<InProcessProjectService>();
    var nav = sp.GetRequiredService<INavigationAdapter>();
    return new ProjectEditorPresenter(store, nav, store.Snapshot());
});

var app = builder.Build();

if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Error", createScopeForErrors: true);
    app.UseHsts();
}

app.UseAntiforgery();
app.MapStaticAssets();
app.MapRazorComponents<App>()
    .AddInteractiveServerRenderMode();

app.Run();

public partial class Program;
