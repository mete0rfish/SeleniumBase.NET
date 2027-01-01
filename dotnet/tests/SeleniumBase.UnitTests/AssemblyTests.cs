using System.Reflection;
using Xunit;

namespace SeleniumBase.UnitTests;

public sealed class AssemblyTests
{
    [Fact]
    public void GetAssemblyName_ValidLibrary_ReturnsSeleniumBase()
    {
        AssemblyName assemblyName = ReadLibraryName();

        Assert.Equal("SeleniumBase", assemblyName.Name);
    }

    [Fact]
    public void GetAssemblyName_ValidLibrary_HasVersion()
    {
        Version? version = ReadLibraryName().Version;

        Assert.NotNull(version);
        Assert.NotEqual(new Version(0, 0, 0, 0), version);
    }

    private static AssemblyName ReadLibraryName()
    {
        string path = Path.Combine(AppContext.BaseDirectory, "SeleniumBase.dll");
        return AssemblyName.GetAssemblyName(path);
    }
}
