# 개발 및 테스트 지침

## 1. 개발 기본 원칙

- [AGENTS.md](../../AGENTS.md)의 프로젝트 목표와 개발 원칙을 준수한다.
- 포팅 문서에 정의된 기능 ID를 기준으로 작업한다.
- P0 기능을 우선 구현한다.
- 기존 Python 소스코드를 원본 동작의 참조 자료로 활용한다.
- 기능 단위로 구현하고 검증한다.

## 2. 기능 개발 절차

### Step 1. 요구사항 확인

- [핵심 기능 체크리스트](05-core-checklist.md)에서 대상 기능의 ID와 우선순위를 확인한다.
- [MVP 개발 범위](06-mvp-scope.md)의 인수 조건을 확인한다.
- [기능 평가표](04-feature-evaluation.csv)에서 관련 의존 기능을 찾고 구현 여부를 확인한다.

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
- 구현 상태 및 제약사항을 기록한다.
- 필요한 경우 사용 예제를 추가한다.

## 3. 테스트 정책

### 테스트 구성

| 구분 | 프로젝트 | 대상 |
|---|---|---|
| 단위 테스트 | SeleniumBase.UnitTests | net10.0 |
| 통합 테스트 | SeleniumBase.IntegrationTests | net10.0 |
| 사용 예제 | SeleniumBase.Samples | net10.0 |

테스트 프레임워크는 xUnit을 사용한다.

### 단위 테스트

- 브라우저 실행 없이 검증할 수 있는 기능을 대상으로 한다.
- 정상 입력, 잘못된 입력, 경계값을 검증한다.
- 시간 초과 및 작업 취소를 검증한다.
- 테스트 간 실행 순서에 의존하지 않는다.

### 통합 테스트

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

[솔루션 구조](08-architecture.md)를 생성한 후 저장소 루트에서 `dotnet/`으로 이동한다.
이 위치에서 .NET CLI를 실행하면 `dotnet/global.json`의 SDK 선택 기준이 적용된다.
아래 명령은 위에서부터 순서대로 실행한다.

```bash
# 저장소 루트에서 C# 솔루션 루트로 이동
cd dotnet
dotnet --version

# 패키지 복원
dotnet restore SeleniumBase.NET.sln

# 전체 대상 프레임워크 빌드
dotnet build SeleniumBase.NET.sln -c Release --no-restore

# 단위 테스트
dotnet test tests/SeleniumBase.UnitTests -c Release -f net10.0 --no-build

# 통합 테스트
dotnet test tests/SeleniumBase.IntegrationTests -c Release -f net10.0 --no-build

# 사용 예제 실행
dotnet run --project samples/SeleniumBase.Samples -c Release -f net10.0 --no-build

# 코드 스타일 검사
dotnet format SeleniumBase.NET.sln --verify-no-changes
```

코드를 변경한 뒤에는 다시 빌드하고 테스트한다. [포팅 분석 도구](06-mvp-scope.md#재현-방법)는 기존과 같이 저장소 루트에서 실행한다.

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
- [ ] 관련 문서 갱신
- [ ] 불필요한 변경 사항 확인
- [ ] 민감한 정보 포함 여부 확인
