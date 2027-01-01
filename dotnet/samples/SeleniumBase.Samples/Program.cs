using System.Reflection;
using System.Runtime.InteropServices;
using System.Runtime.Versioning;

Console.WriteLine("========================================");
Console.WriteLine(" SeleniumBase.NET Samples");
Console.WriteLine("========================================");
Console.WriteLine();

try
{
    Assembly library = Assembly.Load("SeleniumBase");
    AssemblyName identity = library.GetName();
    string? targetFramework = library.GetCustomAttribute<TargetFrameworkAttribute>()?.FrameworkName;

    Console.WriteLine($"Assembly Name     : {identity.Name}");
    Console.WriteLine($"Assembly Version  : {identity.Version}");
    Console.WriteLine($"Target Framework  : {targetFramework ?? "확인할 수 없음"}");
    Console.WriteLine($"Runtime           : {RuntimeInformation.FrameworkDescription}");
    Console.WriteLine();
    Console.WriteLine("SeleniumBase.dll 로드에 성공했습니다.");
    return 0;
}
catch (Exception exception) when (exception is FileNotFoundException or FileLoadException or BadImageFormatException)
{
    Console.Error.WriteLine($"SeleniumBase.dll 로드에 실패했습니다. {exception.Message}");
    return 1;
}
