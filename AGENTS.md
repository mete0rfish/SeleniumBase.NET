# AGENTS.md

## 1. 프로젝트 개요

### 프로젝트명

SeleniumBase.NET

### 개발 목표

Python 기반 SeleniumBase의 핵심 기능을 C#으로 포팅하여 웹 자동화 및 크롤링에 특화된 .NET 라이브러리를 개발한다.

다양한 .NET 환경의 C# 프로젝트에서 DLL을 참조하여 간편하게 브라우저를 제어할 수 있도록 한다.

### 핵심 요구사항

- Google Chrome 전용 지원
- CDP Mode 및 UC Mode 최우선 지원
- Pure CDP Mode 지원
- 동적 웹페이지 자동화 및 데이터 크롤링 지원
- 직관적이고 일관성 있는 공개 API 제공
- 비동기 처리 및 작업 취소 지원
- 안정적인 브라우저 세션 및 자원 관리
- 외부 라이브러리 의존성 최소화
- Python 런타임 없이 독립적으로 실행
- 멀티 타기팅을 통한 하위 호환성 확보

## 2. 기술 스택

| 구분 | 기술 |
|---|---|
| 언어 | C# |
| 개발 SDK | .NET 10 SDK (`dotnet/global.json`) |
| 라이브러리 | SDK 스타일 클래스 라이브러리 (`SeleniumBase.dll`) |
| 라이브러리 빌드 대상 | `netstandard2.0`, `net8.0`, `net10.0` |
| 테스트 및 콘솔 예제 | `net10.0` 전용, 라이브러리 프로젝트 직접 참조 |
| 테스트 실행 | xUnit v3, VSTest (`xunit.runner.visualstudio`) |
| 공통 빌드 설정 | `dotnet/Directory.Build.props` |
| NuGet 버전 중앙 관리 | `dotnet/Directory.Packages.props` |
| 코드 스타일 | `dotnet/.editorconfig` |
| 브라우저 및 통신 계획 | Google Chrome, Selenium.WebDriver, Chrome DevTools Protocol (CDP) |
| 네트워크 및 JSON 계획 | System.Net.WebSockets, System.Net.Http, System.Text.Json |
| 비동기 및 로깅 계획 | Task, async/await, CancellationToken, Microsoft.Extensions.Logging.Abstractions |

Phase 1에서 직접 추가한 NuGet 패키지는 테스트 전용이다. 라이브러리의 실제 의존성은 [프로젝트 파일](dotnet/src/SeleniumBase/SeleniumBase.csproj)에서, 검증 범위는 [개발 진행 현황](docs/porting/11-development-progress.md)에서 확인한다.

## 3. 멀티 타기팅 및 호환성 정책

### 대상 프레임워크

```xml
<PropertyGroup>
  <TargetFrameworks>netstandard2.0;net8.0;net10.0</TargetFrameworks>
</PropertyGroup>
```

| 대상 프레임워크 | 지원 목적 | 런타임 검증 및 테스트 |
|---|---|---|
| netstandard2.0 | .NET Framework 4.8.1 및 이전 .NET 환경 호환 | 제외 |
| net8.0 | .NET 8 이상 환경 지원 | 제외 |
| net10.0 | 최신 .NET 환경 지원 및 개발 기준 | 수행 |

### 호환성 관리 원칙

- 개발 SDK는 .NET 10을 사용한다.
- 라이브러리는 세 가지 대상 프레임워크로 빌드할 수 있도록 유지한다.
- 공통 소스코드는 대상 프레임워크 간 호환성을 우선 고려한다.
- 프레임워크별 API 차이는 별도의 호환성 계층에서 처리한다.
- 조건부 컴파일은 필요한 경우에만 사용한다.
- 대상 프레임워크 간 공개 API의 일관성을 유지한다.
- 외부 NuGet 패키지 도입 시 대상 프레임워크 지원 여부를 확인한다.

### 검증 및 테스트 정책

- 모든 개발 과정의 기능 검증 및 테스트는 .NET 10 환경에서만 수행한다.
- 테스트와 사용 예제 프로젝트의 대상 프레임워크는 `net10.0`으로 고정한다.
- 단위 테스트, 통합 테스트, 브라우저 실행 테스트는 .NET 10에서만 수행한다.
- 하위 프레임워크에 대한 별도의 테스트 프로젝트를 생성하지 않는다.
- 하위 프레임워크의 빌드 호환성과 실제 런타임 검증을 구분한다.
- 별도 요청이 없는 한 하위 런타임 환경을 설치하거나 실행하지 않는다.

## 4. 개발 원칙

### 작업 디렉터리

- 하나의 Git 저장소에서 C# 솔루션과 설정, 소스, 테스트, 예제는 `dotnet/` 아래에 둔다.
- .NET CLI 명령은 `dotnet/SeleniumBase.NET.sln`이 있는 `dotnet/`에서 실행한다.
- 포팅 문서와 분석 도구는 저장소 루트의 `docs/porting/`과 `tools/porting/`에 유지한다.

### 포팅 원칙

- 원본 Python 소스코드를 참조하여 기능과 동작 원리를 파악한다.
- C# 및 .NET 환경에 적합한 방식으로 재설계한다.
- Selenium .NET 및 .NET 표준 라이브러리의 기능을 우선 활용한다.
- 중복 기능과 레거시 호환용 API를 통합한다.
- 기존 Python 원본과 예제(`seleniumbase/`, `examples/`, `integrations/`, `sbase/` 등)는 제자리에 보존하고 별도 승인 없이 수정·이동·삭제하지 않는다.
- 포팅 문서에 정의된 기능 범위와 우선순위를 준수한다.

### 코딩 원칙

- Microsoft 공식 C# 코딩 컨벤션을 준수한다.
- 코드 식별자는 영어로 작성한다.
- 주석 및 개발 문서는 한국어로 작성한다.
- 공개 API에는 XML 문서 주석을 작성한다.
- 비동기 처리와 명시적인 자원 해제를 기본으로 한다.
- 코드 중복과 불필요한 추상화를 최소화한다.
- 상세 규칙은 C# 코딩 컨벤션 문서를 따른다.

## 5. 개발 우선순위

| 등급 | 기능 수 | 개발 방침 |
|---|---:|---|
| P0 | 26개 | 필수 구현 |
| P1 | 22개 | 우선 추가 |
| P2 | 16개 | 선택적 구현 |
| P3 | 39개 | 구현 제외 |
| 합계 | 103개 | 전체 분석 대상 |

CDP Mode와 UC Mode의 기술적 실현 가능성을 우선 검증한다.

상세 개발 범위는 MVP 개발 범위 문서를 따른다.

## 6. 포팅 문서

포팅 관련 문서는 `docs/porting/` 디렉터리에서 관리한다.

| 번호 | 문서 | 주요 내용 | 상태 |
|---|---|---|---|
| 01 | [feature-catalog.md](docs/porting/01-feature-catalog.md) | 전체 기능 목록 및 분류 | 작성 완료 |
| 02 | [api-inventory.csv](docs/porting/02-api-inventory.csv) | 원본 API 및 소스코드 위치 | 작성 완료 |
| 03 | [dotnet-comparison.md](docs/porting/03-dotnet-comparison.md) | Selenium .NET 기능 비교 | 작성 완료 |
| 04 | [feature-evaluation.csv](docs/porting/04-feature-evaluation.csv) | 기능 평가 및 의존성 | 작성 완료 |
| 05 | [core-checklist.md](docs/porting/05-core-checklist.md) | 핵심 기능 선정 체크리스트 | 작성 완료 |
| 06 | [mvp-scope.md](docs/porting/06-mvp-scope.md) | MVP 개발 범위 및 인수 조건 | 작성 완료 |
| 07 | [coding-conventions.md](docs/porting/07-coding-conventions.md) | Microsoft C# 코딩 컨벤션 | 작성 완료 |
| 08 | [architecture.md](docs/porting/08-architecture.md) | 프로젝트 구조 및 아키텍처 | 작성 완료 |
| 09 | [development-guidelines.md](docs/porting/09-development-guidelines.md) | 개발 및 테스트 상세 규칙 | 작성 완료 |
| 10 | [compatibility.md](docs/porting/10-compatibility.md) | 멀티 타기팅 및 호환성 관리 | 작성 완료 |
| 11 | [development-progress.md](docs/porting/11-development-progress.md) | 개발 진행 현황, 구현 및 검증 상태, 이슈, 개발 이력 및 다음 작업 | 지속 관리 |

## 7. AI 에이전트 작업 지침

### 파일 변경 사전 승인

- 파일을 추가·수정·삭제하기 전에 반드시 사용자에게 설명하고 명시적인 승인을 기다린다. 읽기와 변경 없는 조회는 바로 수행할 수 있다.
- 이름 변경, 이동, 덮어쓰기와 명령·스크립트·빌드·테스트·외부 도구가 만드는 파일 변경도 포함한다.
- 현재 작업이 어느 단계인지, 지금 변경이 필요한 이유와 변경 후 사용자가 얻게 될 결과를 쉬운 한국어로 설명한다. 코드나 명령어만 제시하지 않는다.
- 대상 파일과 작업 종류를 각각 밝힌다. 삭제하거나 덮어쓸 때는 사라지는 내용과 복구 가능 여부도 알린다.
- 마지막에 “이 변경을 진행해도 될까요?”라고 묻는다. 일반적인 작업 요청, 무응답, 자동 승인 또는 이전 작업의 승인을 이번 변경의 승인으로 간주하지 않는다.
- 승인은 설명한 대상과 목적에 한해 한 번만 적용한다. 대상이나 범위가 달라지거나 추가 변경이 필요하면 실행 전에 다시 설명하고 승인을 받는다.
- 거절되거나 답이 불명확하면 변경하지 않는다. 다른 도구로 우회하거나 이후 작업까지 자동으로 허용하는 권한을 요청하지 않는다.

승인 요청 예시

> 지금은 첫 버전에 포함할 기능을 정리하는 단계입니다. 검토표에서 선택한 기능이 개발 범위 문서에 빠져 있어 두 문서의 내용이 다릅니다.
> `docs/porting/06-mvp-scope.md`를 수정하면 개발자가 선택하신 기능을 빠뜨리지 않고 확인할 수 있습니다. 이 변경을 진행해도 될까요?

### 개발 진행 현황 관리

- 개발 작업 시작 전 [개발 진행 현황](docs/porting/11-development-progress.md)을 확인한다.
- 현재 개발 단계, 이전 작업 결과, 미해결 이슈 및 다음 작업을 파악한다.
- 기존 포팅 문서의 기능 ID를 기준으로 작업한다.
- 작업 대상의 선행 기능 및 인수 조건을 확인한다.
- 작업 종료 또는 중단 시 개발 진행 현황을 갱신한다.
- 구현 완료와 검증 완료를 구분하여 기록한다.
- 실제 수행한 빌드 및 테스트 결과만 기록한다.
- 기술적 제약사항과 미해결 문제를 기록한다.
- 주요 설계 결정과 변경 사유를 기록한다.
- 다음 세션에서 작업을 이어갈 수 있도록 다음 작업을 명시한다.
- 개발 진행 문서 변경에도 파일 변경 사전 승인 규칙을 적용한다.
- 승인 요청 시 관련 코드 변경과 진행 문서 갱신을 함께 제안한다.
- 사용자 요청으로 커밋할 때 관련 코드와 진행 문서 변경을 함께 포함한다.
- 사용자가 승인하지 않은 문서 변경은 수행하지 않는다.

### 작업 시작 전

- 프로젝트 목표와 관련 포팅 문서를 확인한다.
- 작업 대상 기능의 원본 Python 구현을 확인한다.
- 기존 코드와 기능 간 의존성을 파악한다.
- 멀티 타기팅에 따른 API 호환성을 고려한다.

### 작업 진행 중

- 요청된 작업 범위를 준수한다.
- 기존 코드 구조와 코딩 컨벤션을 유지한다.
- 불필요한 파일 생성 및 리팩터링을 지양한다.
- 민감한 정보와 인증 정보를 코드 및 로그에 기록하지 않는다.
- 주요 기술 스택과 프로젝트 구조를 임의로 변경하지 않는다.

### 작업 완료 후

- .NET 10 SDK를 사용하여 빌드한다.
- 기능 검증 및 테스트는 .NET 10 환경에서만 수행한다.
- 변경 사항에 따라 관련 문서를 갱신한다.
- 변경 내용과 검증 결과를 한국어로 보고한다.
- 사용자 요청 없이 Git 커밋 및 푸시를 수행하지 않는다.
