# 프로젝트 아키텍처

## 1. 설계 목표

- 단일 DLL 기반의 재사용 가능한 라이브러리 제공
- 브라우저 실행 방식과 사용자 API 분리
- CDP Mode 및 UC Mode 우선 지원
- 실행 모드 간 공통 기능 재사용
- 멀티 타기팅에 따른 호환성 관리
- 유지보수성과 테스트 용이성 확보

## 2. 솔루션 구조

하나의 Git 저장소에서 `dotnet/`을 C# 솔루션 루트로 사용한다.
기존 Python 프로젝트와 포팅 도구는 원래 위치에 두어 기존 실행 경로와 문서의 소스 참조를 유지한다.

### Phase 1 완료 시점의 구조

```text
SeleniumBase.NET/
├── AGENTS.md
├── .gitignore
├── .codex/
├── dotnet/
│   ├── SeleniumBase.NET.sln
│   ├── global.json
│   ├── .editorconfig
│   ├── Directory.Build.props
│   ├── Directory.Packages.props
│   ├── src/
│   │   └── SeleniumBase/
│   │       └── SeleniumBase.csproj
│   ├── tests/
│   │   ├── SeleniumBase.UnitTests/
│   │   │   ├── SeleniumBase.UnitTests.csproj
│   │   │   └── AssemblyTests.cs
│   │   └── SeleniumBase.IntegrationTests/
│   │       ├── SeleniumBase.IntegrationTests.csproj
│   │       └── LibraryLoadingTests.cs
│   └── samples/
│       └── SeleniumBase.Samples/
│           ├── SeleniumBase.Samples.csproj
│           └── Program.cs
├── docs/
│   └── porting/
├── tools/
│   └── porting/
├── seleniumbase/
├── examples/
├── integrations/
└── sbase/
```

위 트리는 Git에서 관리하는 주요 경로를 보여 준다. 빌드 결과물과 임시 파일은 생략했다. 기존 Python 원본과 예제는 분석과 동작 비교를 위한 읽기 전용 자료로 취급한다.

### 프로젝트별 책임과 참조 관계

| 프로젝트 | 대상 | Phase 1에서 하는 일 |
|---|---|---|
| [SeleniumBase](../../dotnet/src/SeleniumBase/SeleniumBase.csproj) | `netstandard2.0`, `net8.0`, `net10.0` | 대상별 DLL과 XML 문서 생성 |
| [SeleniumBase.UnitTests](../../dotnet/tests/SeleniumBase.UnitTests/AssemblyTests.cs) | `net10.0` | DLL의 어셈블리 이름과 버전 확인 |
| [SeleniumBase.IntegrationTests](../../dotnet/tests/SeleniumBase.IntegrationTests/LibraryLoadingTests.cs) | `net10.0` | 실제 로드 경로와 대상 프레임워크 확인 |
| [SeleniumBase.Samples](../../dotnet/samples/SeleniumBase.Samples/Program.cs) | `net10.0` | DLL 정보와 현재 런타임을 출력하는 콘솔 예제 |

[솔루션](../../dotnet/SeleniumBase.NET.sln)의 두 테스트 프로젝트와 예제는 각각 `ProjectReference`로 `SeleniumBase.csproj`를 직접 참조한다. 세 프로젝트는 서로 참조하지 않으며, 테스트 패키지는 테스트 프로젝트에만 선언한다. [예제 실행 방법](09-development-guidelines.md#4-빌드-및-테스트-명령어)은 개발 지침에서 확인한다.

### 솔루션 설정 파일

| `dotnet/` 아래 파일 | 역할 |
|---|---|
| [global.json](../../dotnet/global.json) | .NET 10 SDK 선택 |
| [Directory.Build.props](../../dotnet/Directory.Build.props) | 네 프로젝트의 공통 컴파일 및 분석 설정 |
| [Directory.Packages.props](../../dotnet/Directory.Packages.props) | NuGet 패키지 버전 중앙 관리 |
| [.editorconfig](../../dotnet/.editorconfig) | C# 서식과 명명 규칙 및 권장 스타일 설정 |

## 3. 디렉터리별 책임

아래 표와 이후의 계층도는 Phase 2부터 구현할 목표 구조다. Phase 1에서 `dotnet/src/SeleniumBase/` 아래에 등록한 파일은 `SeleniumBase.csproj` 하나다. 기능별 디렉터리는 해당 기능을 구현할 때 이 경로에 생성한다.

| 디렉터리 | 책임 |
|---|---|
| Abstractions | 인터페이스 및 공통 계약 |
| Browser | Chrome 실행 및 브라우저 생명주기 |
| Cdp | CDP 통신 및 이벤트 처리 |
| UC | UC Mode 세션과 연결 상태 관리 |
| Core | 공통 세션 및 핵심 제어 |
| Elements | DOM 요소 검색 및 상태 관리 |
| Actions | 클릭, 입력, 스크롤 등 사용자 동작 |
| Waits | 조건 기반 대기 및 시간 제한 |
| Crawling | HTML, 텍스트, 속성, 링크 추출 |
| Network | 네트워크 요청 및 응답 관찰 |
| Models | 데이터 모델 및 반환 객체 |
| Options | 브라우저 및 라이브러리 설정 |
| Exceptions | 라이브러리 전용 예외 |
| Compatibility | 프레임워크별 호환성 처리 |
| Utilities | 범용 내부 보조 기능 |

## 4. 계층 구조

```text
┌──────────────────────────────────────┐
│         Consumer Application         │
├──────────────────────────────────────┤
│             Public API               │
├──────────────────────────────────────┤
│       Browser Session / Core         │
├────────────┬────────────┬────────────┤
│  Elements  │  Actions   │  Crawling  │
│  Waits     │  Network   │  Options   │
├────────────┴────────────┴────────────┤
│         Browser Abstractions         │
├────────────┬────────────┬────────────┤
│ WebDriver  │  UC Mode   │  Pure CDP  │
├────────────┴────────────┴────────────┤
│    WebDriver / CDP Communication     │
├──────────────────────────────────────┤
│            Google Chrome             │
└──────────────────────────────────────┘
```

## 5. 브라우저 실행 방식

| 실행 방식 | 주요 역할 |
|---|---|
| WebDriver | Selenium 기반 일반 브라우저 제어 |
| UC Mode | UC 세션 및 연결 생명주기 관리 |
| CDP Mode | 기존 브라우저 세션의 CDP 제어 |
| Pure CDP Mode | ChromeDriver 없는 독립 CDP 실행 |

CDP Mode 전환과 Pure CDP Mode 독립 실행을 구분한다.
실행 방식에 따른 세부 차이는 내부 구현에서 관리한다.
모드별 인수 조건은 [MVP 개발 범위](06-mvp-scope.md)를 참조한다.

## 6. 공개 API 설계

- 사용자가 쉽게 이해할 수 있는 메서드 이름을 사용한다.
- 실행 모드 간 공통 기능에는 동일한 API를 제공한다.
- Selenium 및 CDP 내부 구현 타입의 외부 노출을 최소화한다.
- 브라우저 실행 옵션은 Options 객체로 전달한다.
- 세션별 상태를 독립적으로 관리한다.
- 비동기 API를 기본으로 제공한다.
- 지원하지 않는 기능은 명확한 예외로 알린다.

### 목표 사용 예시

```csharp
var options = new BrowserOptions
{
    Mode = BrowserMode.PureCdp,
    Headless = true
};

await using var browser =
    await Browser.LaunchAsync(options);

await browser.NavigateAsync("https://example.com");

await browser.WaitForElementAsync("h1");

var title = await browser.GetTextAsync("h1");
var links = await browser.GetLinksAsync();

Console.WriteLine(title);
```

위 코드는 향후 브라우저 API의 사용 예시다. 실제 메서드 명세는 구현 전에 확정한다. Phase 1에서 실행할 수 있는 [콘솔 예제](../../dotnet/samples/SeleniumBase.Samples/Program.cs)는 Chrome을 시작하지 않고 DLL을 로드한다.

## 7. 의존성 관리

- 순환 참조를 허용하지 않는다.
- 상위 기능은 공통 인터페이스에 의존하도록 설계한다.
- 외부 라이브러리 의존성은 관련 구현 영역에서 관리한다.
- 새로운 프로젝트와 추상화 계층은 필요성이 확인된 경우에 추가한다.
- 프레임워크별 구현 차이는 `Compatibility` 영역에 집중한다.

## 8. 상태 및 생명주기 관리

- 브라우저 세션은 독립적인 상태를 가진다.
- 변경 가능한 전역 상태를 최소화한다.
- 세션의 생성, 연결, 연결 해제, 종료 상태를 구분한다.
- 실행 중인 작업의 취소와 정상 종료를 지원한다.
- 외부에서 전달받은 자원의 소유권을 명확히 한다.
