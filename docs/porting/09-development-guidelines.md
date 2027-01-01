# 개발 및 테스트 지침

## 1. 개발 기본 원칙

- [AGENTS.md](../../AGENTS.md)의 프로젝트 목표와 개발 원칙을 준수한다.
- 포팅 문서에 정의된 기능 ID를 기준으로 작업한다.
- P0 기능을 우선 구현한다.
- 기존 Python 소스코드를 원본 동작의 참조 자료로 활용한다.
- 기능 단위로 구현하고 검증한다.

## 2. 기능 개발 절차

### Step 1. 요구사항 확인

- [개발 진행 현황](11-development-progress.md)에서 현재 단계와 미해결 이슈, 다음 작업을 먼저 확인한다.
- [핵심 기능 체크리스트](05-core-checklist.md)에서 대상 기능의 ID와 우선순위를 확인한다.
- [MVP 개발 범위](06-mvp-scope.md)의 인수 조건을 확인한다.
- [기능 평가표](04-feature-evaluation.csv)에서 관련 의존 기능을 찾고 구현 여부를 확인한다.
- 파일을 변경하기 전에 [사전 승인 절차](../../AGENTS.md#파일-변경-사전-승인)에 따라 코드 변경과 진행 문서 갱신을 함께 제안한다. 승인 범위가 달라지면 다시 승인을 받는다.

### Step 2. 원본 소스코드 분석

- [API 상세 목록](02-api-inventory.csv)에서 원본 구현 위치를 확인한다.
- 메서드의 입력값과 반환값을 분석한다.
- 내부 호출 관계를 확인한다.
- 예외 처리, 자동 대기, 재시도 동작을 확인한다.
- 기존 예제 및 테스트 코드를 확인한다.

### Step 3. C# 구현 설계

- [Selenium .NET 기능 비교](03-dotnet-comparison.md)에서 재사용 가능한 기능을 확인한다.
- .NET 표준 라이브러리 활용 가능성을 검토한다.
- [프로젝트 아키텍처](08-architecture.md)에 따라 공개 API와 내부 구현을 구분한다.
- [멀티 타기팅 호환성](10-compatibility.md)을 확인한다.

### Step 4. 구현

- 기능 단위 테스트를 작성한다.
- [C# 코딩 컨벤션](07-coding-conventions.md)에 따라 구현한다.
- 불필요한 중복 코드를 제거한다.
- 공개 API에 XML 문서 주석을 작성한다.

### Step 5. 검증

- .NET 10 SDK를 사용하여 빌드한다.
- .NET 10 환경에서만 테스트를 수행한다.
- 관련 기능의 회귀 테스트를 수행한다.
- 인수 조건 충족 여부를 확인한다.

### Step 6. 문서 갱신

- 변경된 공개 API를 문서에 반영한다.
- 작업 종료 또는 중단 시 [개발 진행 현황](11-development-progress.md)에 기능 ID별 구현 상태와 검증 상태를 구분해 기록한다. 실제 실행한 검사와 결과, 남은 제약 및 다음 작업을 적는다.
- 필요한 경우 사용 예제를 추가한다.

## 3. 테스트 정책

### 테스트 구성

Phase 1의 두 테스트 프로젝트와 콘솔 예제는 모두 `net10.0`을 대상으로 하며 Chrome 설치 없이 실행할 수 있다.

| 프로젝트 | Phase 1에서 확인하는 내용 | 실행 방법 |
|---|---|---|
| SeleniumBase.UnitTests | 어셈블리 이름과 버전 확인(2건) | `dotnet test` |
| SeleniumBase.IntegrationTests | 로드한 DLL의 경로와 대상 프레임워크 확인(2건) | `dotnet test` |
| SeleniumBase.Samples | DLL 정보와 런타임 출력, 로드 실패 처리 | `dotnet run`으로 별도 실행 |

### 테스트 실행기와 패키지

두 테스트 프로젝트는 xUnit v3를 사용한다. .NET 10 SDK에서 `dotnet test`는 기본적으로 VSTest를 호출한다. 설치한 xUnit 패키지가 기본으로 사용하는 Microsoft.Testing.Platform과 이 실행 방식이 충돌해 두 테스트 프로젝트에만 `IsTestingPlatformApplication=false`를 지정했다. VSTest는 `xunit.runner.visualstudio` 어댑터로 테스트를 검색하고 실행한다.

`Microsoft.NET.Test.Sdk`, `xunit.v3`, `xunit.runner.visualstudio`의 버전은 [Directory.Packages.props](../../dotnet/Directory.Packages.props)에서 관리한다. 두 테스트 프로젝트는 버전 없이 패키지를 참조하고, 어댑터에는 `PrivateAssets="all"`을 지정한다. 라이브러리와 예제는 테스트 패키지를 참조하지 않는다.

### 단위 테스트

- 브라우저 실행 없이 검증할 수 있는 기능을 대상으로 한다.
- 정상 입력, 잘못된 입력, 경계값을 검증한다.
- 시간 초과 및 작업 취소를 검증한다.
- 테스트 간 실행 순서에 의존하지 않는다.

### 통합 테스트

현재 [LibraryLoadingTests](../../dotnet/tests/SeleniumBase.IntegrationTests/LibraryLoadingTests.cs)는 프로젝트 참조를 통해 올바른 DLL을 로드하는지 확인한다. 이 테스트만으로 Chrome 실행이나 외부 프로젝트의 독립 사용(V08)을 검증할 수 없다.

향후 브라우저 통합 테스트에는 다음 기준을 적용한다.

- 실제 Google Chrome을 사용한다.
- 로컬 테스트 페이지를 우선 활용한다.
- 브라우저 실행 및 종료를 검증한다.
- CDP 및 UC Mode의 세션 동작을 검증한다.
- 브라우저 종료 후 자원 정리 여부를 확인한다.

### 테스트 메서드 명명 규칙

`MethodName_Condition_ExpectedResult` 형식을 사용한다.

```text
NavigateAsync_ValidUrl_LoadsPage()
GetTextAsync_ElementExists_ReturnsText()
FindElementAsync_ElementMissing_ThrowsTimeoutException()
```

## 4. 빌드 및 테스트 명령어

### 전체 검증

저장소 루트에서 시작한다. `dotnet/`으로 이동하면 [global.json](../../dotnet/global.json)의 SDK 선택 기준이 적용된다. `dotnet --version`으로 SDK 버전이 `10.0.x`인지 확인한 뒤 복원과 빌드를 진행한다.

```bash
# 저장소 루트에서 C# 솔루션 루트로 이동
cd dotnet
dotnet --version

# 패키지 복원
dotnet restore SeleniumBase.NET.sln

# 전체 대상 프레임워크 빌드
dotnet build SeleniumBase.NET.sln -c Release --no-restore

# 전체 단위 및 통합 테스트
dotnet test SeleniumBase.NET.sln -c Release --no-build

# 사용 예제 실행
dotnet run --project samples/SeleniumBase.Samples -c Release -f net10.0 --no-build

# 코드 스타일 검사
dotnet format SeleniumBase.NET.sln --no-restore --verify-no-changes
```

Phase 1 기준으로 단위 2건과 통합 2건이 통과한다. [콘솔 예제](../../dotnet/samples/SeleniumBase.Samples/Program.cs)는 로드한 `SeleniumBase.dll`의 이름, 버전, 대상 프레임워크와 실행 중인 .NET 런타임을 표시하고 종료 코드 `0`을 반환한다. DLL 누락 등 로드 실패 시 표준 오류에 사유를 출력하고 `1`을 반환한다.

### 테스트 검색과 개별 실행

Release 빌드 후 같은 `dotnet/` 디렉터리에서 필요한 명령만 실행한다. `--no-build`는 기존 결과물을 사용하므로 코드를 변경했다면 먼저 다시 빌드한다.

```bash
# 실행하지 않고 테스트 이름 확인
dotnet test SeleniumBase.NET.sln -c Release --no-build --list-tests

# 단위 테스트
dotnet test tests/SeleniumBase.UnitTests -c Release -f net10.0 --no-build

# 통합 테스트
dotnet test tests/SeleniumBase.IntegrationTests -c Release -f net10.0 --no-build
```

### 포팅 문서 검사

01~06번 문서는 [생성기](../../tools/porting/generate.py)가 관리한다. [검토표](05-core-checklist.md)의 선택과 근거 외에는 생성 원문을 수정한 뒤 [재현 방법](06-mvp-scope.md#재현-방법)에 따라 갱신한다. 저장소 루트에서 `python -B tools/porting/generate.py --check`로 파일을 덮어쓰지 않고 일치 여부를 확인할 수 있다.

## 5. Git 작업 규칙

- 사용자 요청 없이 커밋 및 푸시하지 않는다.
- 작업과 관련 없는 파일을 변경하지 않는다.
- 기존 사용자 변경 사항을 보존한다.
- 빌드 결과물과 임시 파일을 커밋하지 않는다.
- 민감한 정보와 인증 정보를 커밋하지 않는다.
- 커밋 메시지는 한국어로 작성한다.

### 커밋 메시지 형식

| 유형 | 용도 |
|---|---|
| `feat` | 신규 기능 추가 |
| `fix` | 버그 수정 |
| `refactor` | 코드 구조 개선 |
| `docs` | 문서 작성 및 수정 |
| `test` | 테스트 추가 및 수정 |
| `perf` | 성능 개선 |
| `build` | 빌드 및 의존성 변경 |
| `chore` | 기타 유지보수 |

```text
feat: Chrome 브라우저 세션 관리 기능 구현
fix: 요소 검색 시간 초과 처리 오류 수정
docs: CDP 모드 API 명세 추가
```

## 6. 작업 완료 체크리스트

- [ ] 요구사항 및 인수 조건 충족
- [ ] C# 코딩 컨벤션 준수
- [ ] 멀티 타기팅 빌드 확인
- [ ] .NET 10 테스트 통과
- [ ] 예외 처리 및 작업 취소 확인
- [ ] 자원 해제 확인
- [ ] 관련 문서와 개발 진행 현황 갱신
- [ ] 불필요한 변경 사항 확인
- [ ] 민감한 정보 포함 여부 확인
