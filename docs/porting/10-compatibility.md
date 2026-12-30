# 멀티 타기팅 및 호환성 관리

## 1. 기본 정책

SeleniumBase.NET은 다양한 .NET 환경에서 사용할 수 있도록 멀티 타기팅을 적용한다.

개발 SDK는 .NET 10을 사용하며, 런타임 검증과 테스트는 .NET 10 환경에서만 수행한다.

## 2. 대상 프레임워크

| Target Framework | 지원 목적 | 빌드 | 실행 테스트 |
|---|---|:---:|:---:|
| netstandard2.0 | .NET Framework 호환 | O | X |
| net8.0 | .NET 8 이상 지원 | O | X |
| net10.0 | 개발 및 검증 기준 | O | O |

## 3. 프로젝트 설정

저장소 루트 기준으로 `dotnet/global.json`에서 .NET 10 SDK를 선택하고 `dotnet/Directory.Build.props`에서 공통 빌드 설정을 관리한다.
아래 멀티 타기팅 설정은 `dotnet/src/SeleniumBase/SeleniumBase.csproj`에만 적용한다. 테스트와 예제는 `net10.0`만 대상으로 한다.

### 라이브러리 프로젝트

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFrameworks>netstandard2.0;net8.0;net10.0</TargetFrameworks>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <GenerateDocumentationFile>true</GenerateDocumentationFile>
  </PropertyGroup>

  <PropertyGroup Condition="'$(TargetFramework)' == 'netstandard2.0'">
    <LangVersion>10.0</LangVersion>
  </PropertyGroup>
</Project>
```

`netstandard2.0`의 기본 C# 언어 버전은 7.3이다. 위 예시는 Nullable Reference Types와 파일 범위 네임스페이스를 사용하기 위해 해당 대상에 C# 10을 명시하는 제안이다.

Microsoft는 대상 프레임워크의 기본 버전보다 높은 언어 버전을 사용하는 구성을 공식 지원하지 않는다. 이 설정을 적용하기 전에 세 대상의 빌드 호환성을 확인한다. 언어 버전을 높여도 최신 런타임 API가 추가되지는 않는다.

참고 문서로 [C# 언어 버전 구성](https://learn.microsoft.com/ko-kr/dotnet/csharp/language-reference/configure-language-version)을 확인한다.

### 테스트 프로젝트

```xml
<PropertyGroup>
  <TargetFramework>net10.0</TargetFramework>
  <IsPackable>false</IsPackable>
  <IsTestProject>true</IsTestProject>
</PropertyGroup>
```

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

- 세 가지 대상 프레임워크의 지원 여부를 확인한다.
- 필요한 경우 프레임워크별 조건부 패키지 참조를 사용한다.
- 외부 패키지 버전은 `dotnet/Directory.Packages.props`에서 중앙 관리한다.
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
- 단위 테스트는 .NET 10에서만 수행한다.
- 통합 테스트는 .NET 10에서만 수행한다.
- 브라우저 실행 테스트는 .NET 10에서만 수행한다.
- 하위 런타임 전용 테스트 프로젝트를 생성하지 않는다.
- 검증하지 않은 런타임의 실제 동작을 보장하지 않는다.

실행 명령은 [개발 및 테스트 지침](09-development-guidelines.md)을 참조한다.
