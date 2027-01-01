# 멀티 타기팅 및 호환성 관리

## 1. 기본 정책

SeleniumBase.NET은 다양한 .NET 환경에서 사용할 수 있도록 멀티 타기팅을 적용한다.

개발 SDK는 .NET 10을 사용하며, 런타임 검증과 테스트는 .NET 10 환경에서만 수행한다.

## 2. 대상 프레임워크

Phase 1에서 .NET 10 SDK 10.0.405로 확인한 라이브러리 빌드와 실행 범위다.

| 대상 | 지원 목적 | 적용한 C# 버전 | Release 빌드 | 실행 검증 |
|---|---|---|---|---|
| `netstandard2.0` | .NET Framework 호환 | 10.0 명시 | 성공 | 제외 |
| `net8.0` | .NET 8 이상 지원 | 12.0 기본 | 성공 | 제외 |
| `net10.0` | 개발 및 검증 기준 | 14.0 기본 | 성공 | 단위·통합 테스트와 콘솔 예제 |

## 3. 프로젝트 설정

### SDK 및 공통 설정

| 설정 파일 | 적용 범위와 값 |
|---|---|
| [global.json](../../dotnet/global.json) | `version=10.0.100`, `rollForward=latestFeature`, `allowPrerelease=false`. 설치된 정식 .NET 10.0 SDK 중 기준 버전 이상의 최신 버전을 선택한다. |
| [Directory.Build.props](../../dotnet/Directory.Build.props) | 네 프로젝트 모두 `Nullable=enable`, `ImplicitUsings=enable`, `Deterministic=true`, `EnableNETAnalyzers=true`를 상속한다. |
| [Directory.Packages.props](../../dotnet/Directory.Packages.props) | `ManagePackageVersionsCentrally=true`로 NuGet 패키지 버전을 중앙 관리한다. |

### 라이브러리 프로젝트

[SeleniumBase.csproj](../../dotnet/src/SeleniumBase/SeleniumBase.csproj)에만 멀티 타기팅과 XML 문서 생성을 설정했다. 각 대상의 어셈블리 이름과 루트 네임스페이스는 `SeleniumBase`로 동일하다.

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFrameworks>netstandard2.0;net8.0;net10.0</TargetFrameworks>
    <OutputType>Library</OutputType>
    <AssemblyName>SeleniumBase</AssemblyName>
    <RootNamespace>SeleniumBase</RootNamespace>
    <GenerateDocumentationFile>true</GenerateDocumentationFile>
  </PropertyGroup>

  <PropertyGroup Condition="'$(TargetFramework)' == 'netstandard2.0'">
    <LangVersion>10.0</LangVersion>
  </PropertyGroup>
</Project>
```

`netstandard2.0`의 기본 언어 버전은 C# 7.3이다. 세 대상에서 nullable 참조 형식과 암시적 전역 `using`을 함께 사용하기 위해 이 대상에만 C# 10을 명시했다. 이 설정으로 세 대상의 빌드에 성공했다.

**호환성 주의 사항**

Microsoft는 대상 프레임워크의 기본 버전보다 높은 언어 버전을 사용하는 구성을 [공식 지원하지 않는다](https://learn.microsoft.com/ko-kr/dotnet/csharp/language-reference/configure-language-version). SDK를 변경할 때는 세 대상을 다시 빌드한다. 언어 버전을 높여도 최신 런타임 API가 추가되지는 않는다.

### 테스트 및 예제 프로젝트

[단위 테스트](../../dotnet/tests/SeleniumBase.UnitTests/SeleniumBase.UnitTests.csproj), [통합 테스트](../../dotnet/tests/SeleniumBase.IntegrationTests/SeleniumBase.IntegrationTests.csproj), [콘솔 예제](../../dotnet/samples/SeleniumBase.Samples/SeleniumBase.Samples.csproj)는 모두 `TargetFramework=net10.0`, `OutputType=Exe`, `IsPackable=false`를 사용한다. 각 프로젝트가 라이브러리를 참조하면 .NET SDK는 `net10.0`용 DLL을 선택한다.

두 테스트 프로젝트에만 `IsTestProject=true`와 `IsTestingPlatformApplication=false`를 지정했다. [테스트 실행기와 패키지](09-development-guidelines.md#테스트-실행기와-패키지)에서 .NET 10의 VSTest 설정을 설명한다.

## 4. 런타임별 참조 대상

| 소비 프로젝트 | 참조 대상 |
|---|---|
| .NET Framework 4.7.2 | netstandard2.0 |
| .NET Framework 4.8 | netstandard2.0 |
| .NET Framework 4.8.1 | netstandard2.0 |
| .NET 6 | netstandard2.0 |
| .NET 7 | netstandard2.0 |
| .NET 8 | net8.0 |
| .NET 9 | net8.0 |
| .NET 10 | net10.0 |

위 표는 대상 프레임워크의 참조 호환성 기준이다. 실제 실행 호환성은 외부 패키지와 런타임 환경에 따라 달라질 수 있다.

## 5. 주요 API 호환성

| API | netstandard2.0 | net8.0 | net10.0 |
|---|---|---|---|
| HttpClient | 지원 | 지원 | 지원 |
| ClientWebSocket | 지원 | 지원 | 지원 |
| CancellationToken | 지원 | 지원 | 지원 |
| Task | 지원 | 지원 | 지원 |
| System.Text.Json | 패키지 필요 | 지원 | 지원 |
| IAsyncDisposable | 패키지 필요 | 지원 | 지원 |
| IAsyncEnumerable&lt;T&gt; | 패키지 필요 | 지원 | 지원 |
| Task.WaitAsync | 대체 구현 | 지원 | 지원 |
| Process.WaitForExitAsync | 대체 구현 | 지원 | 지원 |
| PeriodicTimer | 대체 구현 | 지원 | 지원 |
| TimeProvider | 패키지 필요 | 지원 | 지원 |
| Random.Shared | 대체 구현 | 지원 | 지원 |

`netstandard2.0`에서 `IAsyncDisposable`과 `IAsyncEnumerable<T>`는 `Microsoft.Bcl.AsyncInterfaces`, `TimeProvider`는 `Microsoft.Bcl.TimeProvider` 패키지의 호환 버전을 검토한다.

## 6. 조건부 컴파일

프레임워크별로 제공되는 API가 다른 경우 조건부 컴파일을 사용할 수 있다.

```csharp
#if NET10_0_OR_GREATER
    // .NET 10 이상 전용 구현
#elif NET8_0_OR_GREATER
    // .NET 8 이상 구현
#elif NETSTANDARD2_0
    // .NET Standard 2.0 호환 구현
#endif
```

### 사용 원칙

- 공통 구현을 우선한다.
- 조건부 컴파일의 범위를 최소화한다.
- 비즈니스 로직에 조건부 컴파일이 분산되지 않도록 한다.
- 호환성 처리는 `dotnet/src/SeleniumBase/Compatibility/`에서 관리한다.
- 동일한 공개 API와 동작을 유지한다.

## 7. NuGet 패키지 관리

- 라이브러리에 추가할 패키지는 세 대상 프레임워크의 지원 여부를 확인한다. 테스트 전용 패키지는 `net10.0`을 기준으로 확인한다.
- 필요한 경우 프레임워크별 조건부 패키지 참조를 사용한다.
- 패키지 버전은 `dotnet/Directory.Packages.props`의 `PackageVersion`에 지정한다. 해당 패키지를 사용하는 프로젝트에서만 버전 없는 `PackageReference`를 추가한다.
- 불필요한 패키지 참조와 중복 의존성을 제거한다.
- 최신 버전보다 대상 프레임워크 호환성과 안정성을 우선한다.

## 8. 빌드 결과물

저장소 루트에서 본 라이브러리의 Release 빌드 결과물 경로는 다음과 같다.

```text
dotnet/src/SeleniumBase/bin/
└── Release/
    ├── netstandard2.0/
    │   ├── SeleniumBase.dll
    │   └── SeleniumBase.xml
    ├── net8.0/
    │   ├── SeleniumBase.dll
    │   └── SeleniumBase.xml
    └── net10.0/
        ├── SeleniumBase.dll
        └── SeleniumBase.xml
```

배포 시에는 각 대상 프레임워크에 필요한 외부 의존성도 함께 관리한다.

## 9. 검증 범위

- 세 가지 대상 프레임워크의 컴파일 가능 여부를 확인한다.
- 단위·통합 테스트, 콘솔 예제와 향후 브라우저 실행 테스트는 .NET 10에서만 수행한다.
- 솔루션의 프로젝트 참조와 외부 프로젝트에서 배포용 DLL을 직접 사용하는 [독립성 검증(V08)](11-development-progress.md#4-기술-검증-현황)을 구분한다.
- 하위 런타임 전용 테스트 프로젝트를 생성하지 않는다.
- 검증하지 않은 런타임의 실제 동작을 보장하지 않는다.

실행 명령은 [개발 및 테스트 지침](09-development-guidelines.md)을 참조한다.
