using System.Reflection;
using System.Runtime.Versioning;
using Xunit;

namespace SeleniumBase.IntegrationTests;

public sealed class LibraryLoadingTests
{
    [Fact]
    public void Load_ReferencedLibrary_LoadsSuccessfully()
    {
        Assembly library = Assembly.Load("SeleniumBase");

        Assert.Equal(Path.Combine(AppContext.BaseDirectory, "SeleniumBase.dll"), library.Location);
    }

    [Fact]
    public void Load_Net10Project_UsesNet10Assembly()
    {
        Assembly library = Assembly.Load("SeleniumBase");
        TargetFrameworkAttribute? framework = library.GetCustomAttribute<TargetFrameworkAttribute>();

        Assert.Equal(".NETCoreApp,Version=v10.0", framework?.FrameworkName);
    }
}
