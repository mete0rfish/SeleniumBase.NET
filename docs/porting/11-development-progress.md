# SeleniumBase.NET 개발 진행 현황

## 1. 프로젝트 현황

| 항목 | 내용 |
|---|---|
| 프로젝트명 | SeleniumBase.NET |
| 현재 단계 | Phase 1 완료 · Step 7 사용 예제 프로젝트 생성 및 실행 검증 완료 |
| 다음 단계 | Phase 2 브라우저 세션 및 공통 기반 구현 · 브라우저 공개 API 및 옵션 설계 |
| C# 솔루션 경로 | [dotnet/SeleniumBase.NET.sln](../../dotnet/SeleniumBase.NET.sln) |
| 개발 SDK | .NET 10 SDK |
| 라이브러리 빌드 대상 | netstandard2.0, net8.0, net10.0 |
| 테스트 환경 | .NET 10 |
| 지원 브라우저 | Google Chrome |
| 최우선 기능 | CDP Mode, UC Mode, Pure CDP Mode |

### 전체 진행률

| 우선순위 | 전체 | 구현 완료 | 검증 완료 | 검증 진행률 |
|---|---:|---:|---:|---:|
| P0 필수 | 26 | 0 | 0 | 0% |
| P1 우선 추가 | 22 | 0 | 0 | 0% |
| P2 선택 구현 | 16 | 0 | 0 | 0% |
| P3 구현 제외 | 39 | — | — | — |

MVP 진행률은 P0 기능 26개 중 검증이 완료된 기능의 비율로 계산한다.

### 상태 표시 기준

| 상태 | 의미 |
|---|---|
| ⬜ 미착수 | 작업을 시작하지 않음 |
| 🟦 진행 중 | 분석, 설계 또는 구현 진행 중 |
| 🟨 구현 완료 | 구현을 마치고 검증 대기 중 |
| ✅ 검증 완료 | 인수 조건 충족 및 관련 테스트 통과 |
| ❌ 검증 실패 | 테스트 실패 또는 인수 조건 미충족 |
| ⛔ 차단 | 기술적 문제 또는 선행 작업으로 진행 불가 |
| ⏸️ 보류 | 사용자 결정에 따라 작업 연기 |

## 2. 단계별 개발 현황

| 단계 | 작업 내용 | 상태 |
|---|---|---|
| Phase 0 | 기존 프로젝트 분석 및 포팅 설계 | ✅ 완료 |
| Phase 1 | 솔루션 및 개발 환경 구성 | ✅ 완료 |
| Phase 2 | 브라우저 세션 및 공통 기반 구현 | ⬜ 미착수 |
| Phase 3 | CDP Mode 및 UC Mode 기술 검증 | ⬜ 미착수 |
| Phase 4 | 웹 자동화 핵심 기능 구현 | ⬜ 미착수 |
| Phase 5 | 크롤링 및 데이터 추출 기능 구현 | ⬜ 미착수 |
| Phase 6 | 통합 테스트 및 안정성 검증 | ⬜ 미착수 |
| Phase 7 | DLL 배포 준비 | ⬜ 미착수 |

### Phase 0. 기존 프로젝트 분석 및 포팅 설계

- [x] 기존 Python 프로젝트 기능 목록화
- [x] 원본 API 및 소스코드 위치 분석
- [x] Selenium .NET 기능 비교
- [x] 기능별 우선순위 평가
- [x] MVP 개발 범위 확정
- [x] 기술 스택 및 멀티 타기팅 정책 수립
- [x] 프로젝트 아키텍처 설계
- [x] 코딩 컨벤션 및 개발 지침 작성

### Phase 1. 솔루션 및 개발 환경 구성

- [x] .NET 10 SDK 준비 및 `dotnet/global.json` 구성
- [x] `dotnet/SeleniumBase.NET.sln` 생성
- [x] [SeleniumBase.csproj](../../dotnet/src/SeleniumBase/SeleniumBase.csproj) 클래스 라이브러리 생성 및 솔루션 등록
- [x] 라이브러리에 멀티 타기팅 설정
- [x] [Directory.Build.props](../../dotnet/Directory.Build.props)에 공통 빌드 설정 구성
- [x] [Directory.Packages.props](../../dotnet/Directory.Packages.props)에 NuGet 패키지 중앙 관리 설정
- [x] [.editorconfig](../../dotnet/.editorconfig)에 C# 코딩 규칙 적용
- [x] 저장소 루트의 `.gitignore`에서 .NET 빌드 및 테스트 결과물 제외
- [x] [SeleniumBase.UnitTests](../../dotnet/tests/SeleniumBase.UnitTests/SeleniumBase.UnitTests.csproj) 단위 테스트 프로젝트 생성 및 솔루션 등록
- [x] [SeleniumBase.IntegrationTests](../../dotnet/tests/SeleniumBase.IntegrationTests/SeleniumBase.IntegrationTests.csproj) 통합 테스트 프로젝트 생성 및 솔루션 등록
- [x] [SeleniumBase.Samples](../../dotnet/samples/SeleniumBase.Samples/SeleniumBase.Samples.csproj) 사용 예제 프로젝트 생성 및 솔루션 등록
- [x] 세 대상 프레임워크의 Release 빌드 및 DLL·XML 생성 확인
- [x] .NET 10에서 초기 단위·통합 테스트 검색 및 실행 확인
- [x] .NET 10에서 사용 예제 실행 확인
- [x] C# 코드 스타일 검사

### Phase 2. 브라우저 세션 및 공통 기반 구현

- [ ] 브라우저 공개 API 및 옵션 설계
- [ ] Chrome 프로세스 및 세션 관리
- [ ] 연결 상태 관리
- [ ] 예외 처리 체계 구현
- [ ] 제한 시간 및 작업 취소 처리
- [ ] 로깅 인터페이스 연동
- [ ] 자원 해제 및 종료 처리
- [ ] 탭 관리 기반 구현

### Phase 3. CDP Mode 및 UC Mode 기술 검증

- [ ] CDP WebSocket 연결
- [ ] CDP 명령 전송 및 응답 처리
- [ ] CDP 이벤트 구독 및 해제
- [ ] UC Mode 실행 및 연결 관리
- [ ] WebDriver 연결 해제 및 재연결
- [ ] UC Mode에서 CDP Mode로 전환
- [ ] 모드 전환 시 세션 및 탭 상태 유지
- [ ] Pure CDP Mode 독립 실행
- [ ] 각 실행 모드 종료 및 자원 정리
- [ ] 기술 검증 결과 및 제약사항 기록

### Phase 4. 웹 자동화 핵심 기능 구현

- [ ] 페이지 이동 및 준비 상태 확인
- [ ] CSS 및 XPath 요소 검색
- [ ] 요소 상태 확인
- [ ] 클릭 및 텍스트 입력
- [ ] 스크롤
- [ ] 자동 대기 및 요소 재탐색
- [ ] JavaScript 실행
- [ ] 창 및 탭 전환

### Phase 5. 크롤링 및 데이터 추출 기능 구현

- [ ] 페이지 정보 및 HTML 조회
- [ ] 요소 텍스트 추출
- [ ] 속성, 프로퍼티 및 입력값 조회
- [ ] 링크 수집 및 중복 제거
- [ ] 동적 목록 변화 감지
- [ ] 쿠키 관리
- [ ] 네트워크 이벤트 관찰

### Phase 6. 통합 테스트 및 안정성 검증

- [ ] P0 기능별 인수 조건 확인
- [ ] CDP 및 UC Mode 통합 테스트
- [ ] Pure CDP Mode 통합 테스트
- [ ] 동적 웹페이지 크롤링 테스트
- [ ] 세션 격리 및 자원 누수 확인
- [ ] 예외, 시간 초과 및 작업 취소 검증
- [ ] 멀티 타기팅 빌드 확인
- [ ] 전체 회귀 테스트

### Phase 7. DLL 배포 준비

- [ ] 공개 API 검토
- [ ] XML 문서 주석 검토
- [ ] 외부 의존성 검토
- [ ] Release 빌드 확인
- [ ] 별도 C# 프로젝트에서 DLL 참조 검증
- [ ] 사용 예제 및 개발 문서 작성
- [ ] 배포 산출물 확인

## 3. P0 기능별 개발 현황

기능 ID 및 인수 조건은 [MVP 개발 범위](06-mvp-scope.md)를 기준으로 한다.

### 3.1. CDP Mode 및 UC Mode

| ID | 기능 | 구현 | 테스트 | 비고 |
|---|---|---|---|---|
| 14-001 | CDP 모드 시작·전환 | ⬜ | 미실행 | 최우선 |
| 14-002 | CDP 명령·이벤트 | ⬜ | 미실행 | 최우선 |
| 14-003 | 독립 CDP 브라우저·탭 | ⬜ | 미실행 | Pure CDP |
| 15-001 | UC 실행·연결 관리 | ⬜ | 미실행 | 최우선 |

### 3.2. 브라우저 및 세션 관리

| ID | 기능 | 구현 | 테스트 | 비고 |
|---|---|---|---|---|
| 01-001 | 브라우저 시작·종료 | ⬜ | 미실행 | |
| 01-004 | 연결 상태 확인 | ⬜ | 미실행 | |
| 02-001 | 기본 실행 옵션 | ⬜ | 미실행 | |
| 10-001 | 창·탭 전환 | ⬜ | 미실행 | |
| 11-001 | 쿠키 관리 | ⬜ | 미실행 | |

### 3.3. 페이지 탐색 및 요소 검색

| ID | 기능 | 구현 | 테스트 | 비고 |
|---|---|---|---|---|
| 03-001 | URL 이동 | ⬜ | 미실행 | |
| 04-001 | 단일 요소 검색 | ⬜ | 미실행 | |
| 04-002 | 여러 요소 검색 | ⬜ | 미실행 | |
| 04-005 | 요소 상태 확인 | ⬜ | 미실행 | |

### 3.4. 요소 조작

| ID | 기능 | 구현 | 테스트 | 비고 |
|---|---|---|---|---|
| 05-001 | 기본 클릭 | ⬜ | 미실행 | |
| 05-004 | 텍스트 교체 | ⬜ | 미실행 | |
| 06-002 | 스크롤 | ⬜ | 미실행 | |
| 09-001 | 스크립트 실행 | ⬜ | 미실행 | |

### 3.5. 대기 및 안정성

| ID | 기능 | 구현 | 테스트 | 비고 |
|---|---|---|---|---|
| 07-001 | 제한 시간·실패 처리 | ⬜ | 미실행 | |
| 07-002 | 요소 자동 대기·재탐색 | ⬜ | 미실행 | |
| 07-003 | 텍스트·속성·복합 대기 | ⬜ | 미실행 | |
| 07-004 | 페이지 준비 대기 | ⬜ | 미실행 | |

### 3.6. 데이터 추출 및 네트워크

| ID | 기능 | 구현 | 테스트 | 비고 |
|---|---|---|---|---|
| 08-001 | 페이지 정보·소스 | ⬜ | 미실행 | |
| 08-002 | 요소 텍스트 | ⬜ | 미실행 | |
| 08-003 | 속성·프로퍼티·값 | ⬜ | 미실행 | |
| 08-004 | HTML 파싱·링크 수집 | ⬜ | 미실행 | |
| 13-002 | 네트워크·콘솔 관찰 | ⬜ | 미실행 | |

## 4. 기술 검증 현황

프로젝트의 핵심 기술적 불확실성을 우선 확인한다.

| 번호 | 검증 항목 | 성공 기준 | 결과 |
|---|---|---|---|
| V01 | CDP 통신 | 명령과 응답 대응 및 이벤트 수신 | 미실행 |
| V02 | UC 실행 | Chrome 실행 및 세션 연결 성공 | 미실행 |
| V03 | UC 재연결 | 연결 해제 후 기존 세션 복구 | 미실행 |
| V04 | 모드 전환 | 동일한 탭, 주소 및 입력값 유지 | 미실행 |
| V05 | Pure CDP | ChromeDriver 없이 독립 실행 및 수집 | 미실행 |
| V06 | 자원 관리 | 종료 후 소유 프로세스 및 연결 정리 | 미실행 |
| V07 | 멀티 타기팅 | 세 대상 프레임워크 빌드 성공 | 통과 (2027-01-01) |
| V08 | DLL 독립성 | 외부 C# 프로젝트에서 Python 없이 사용 | 미실행 |

기술 검증 성공은 해당 기능의 전체 구현 완료와 별도로 관리한다.

## 5. 빌드 및 테스트 현황

### 개발 환경 확인 (2026-12-30)

- Debian 13 x64 작업 공간의 `/workspace/.dotnet/`에 SDK 10.0.405를 설치했다. 설치 파일의 SHA-512가 Microsoft 배포 정보와 일치했다.
- `dotnet/`에서 `dotnet --info`로 `global.json` 적용과 SDK 10.0.405, .NET 런타임 10.0.16을 확인했다.
- `global.json`은 10.0.100 이상 설치된 .NET 10.0 정식 SDK 중 최신 버전을 선택한다. 미리 보기 버전은 제외한다.
- 외부 네트워크 접근이 허용된 환경에서 `dotnet package search xunit --take 1`로 nuget.org 조회에 성공했다.

### NuGet 패키지 중앙 관리 검증 (2026-12-31)

라이브러리와 임시 `net10.0` 프로젝트에서 동일한 `dotnet/Directory.Packages.props`가 적용되는 것을 확인했다.
임시 프로젝트는 각 `PackageReference`에 버전을 지정하지 않고 아래 세 패키지를 복원했다. Release 빌드도 경고와 오류 없이 성공했다.

| 테스트 패키지 | 중앙 설정에서 복원된 버전 |
|---|---|
| Microsoft.NET.Test.Sdk | 18.13.0 |
| xunit.v3 | 4.0.4 |
| xunit.runner.visualstudio | 4.0.2 |

세 대상의 라이브러리 의존성 목록에 테스트 패키지가 없음을 확인했다. 같은 커밋에서 중앙 설정을 적용한 빌드와 생략한 빌드의 DLL·XML 6개가 각각 일치했다.
검증용 임시 프로젝트는 삭제했다. Step 6에서 두 테스트 프로젝트가 위 버전을 그대로 사용하는 것을 확인했다.

### C# 코딩 규칙 검증 (2026-12-31)

[C# 코딩 컨벤션](07-coding-conventions.md)에 따라 `dotnet/` 아래의 C# 파일에 서식·명명 규칙을 경고로, 권장 스타일을 제안으로 설정했다.
`dotnet/`에서 `dotnet format SeleniumBase.NET.sln --no-restore --verify-no-changes` 검사를 통과했다.
Step 5 당시 솔루션에는 직접 작성한 C# 소스가 없어 별도의 임시 `net10.0` 프로젝트에서 규칙을 검증했다.

| 검사 | 확인 결과 |
|---|---|
| 명명 규칙 | 잘못된 접두사, 대소문자, `Async` 접미사 누락 등 12건에서 IDE1006 경고 확인 |
| 서식 | IDE0055 경고 확인 후 `dotnet format whitespace`로 들여쓰기·중괄호·줄바꿈을 수정하고 재검사 통과 |
| 권장 스타일 | 접근 제한자, 파일 범위 네임스페이스, `readonly`, 기본 자료형, `var`, 불필요한 `this.` 관련 제안 확인 |
| 정상 코드 | `NavigateAsync_ValidUrl_LoadsPage` 등 테스트 메서드를 포함해 스타일 검사 및 Release 빌드 통과 |

임시 프로젝트에서만 `EnforceCodeStyleInBuild`를 활성화해 빌드 경고를 확인한 후 임시 파일을 정리했다.
`Async` 접미사 검사는 `async` 한정자가 있는 메서드에 적용한다. `tests/` 아래에서는 [테스트 메서드 명명 규칙](09-development-guidelines.md#테스트-메서드-명명-규칙)을 따르며, 세 부분의 구성과 의미는 코드 검토에서 확인한다.

### 빌드

| 대상 프레임워크 | 적용된 C# 버전 | Release 빌드 | DLL·XML 생성 | 최종 확인일 |
|---|---|---|---|---|
| netstandard2.0 | 10.0 (명시) | 성공 | 확인 | 2027-01-01 |
| net8.0 | 12.0 (기본) | 성공 | 확인 | 2027-01-01 |
| net10.0 | 14.0 (기본) | 성공 | 확인 | 2027-01-01 |

.NET 10 SDK 10.0.405로 솔루션을 복원하고 세 대상을 빌드했다. 경고와 오류는 각각 0건이었다.
MSBuild에서 세 대상 모두 `Nullable`, `ImplicitUsings`, `Deterministic`, `EnableNETAnalyzers`가 활성화된 것을 확인했다. XML 문서 생성은 라이브러리 프로젝트에만 설정했다.

`dotnet/src/SeleniumBase/bin/Release/<대상 프레임워크>/`에서 DLL의 대상 프레임워크와 XML의 어셈블리 이름을 확인했다. 순차 빌드와 병렬 전체 재빌드에서 생성된 DLL·XML 6개의 SHA-256 값이 각각 일치했다.

이 작업 공간의 제한된 환경에서는 기본 병렬 빌드가 중단됐다. 같은 환경에서는 `dotnet/`에서 복원 후 `dotnet build SeleniumBase.NET.sln -c Release --no-restore --disable-build-servers -m:1`로 순차 빌드에 성공했다. 제한 밖에서는 병렬 빌드도 성공했다.

`git check-ignore`로 기존 `bin/`과 신규 규칙을 포함한 14개 경로가 제외되고, 솔루션·프로젝트·소스·설정 및 Python 영역의 12개 경로가 제외되지 않음을 확인했다.

### 테스트

| 구분 | 실행 환경 | 통과 | 실패 | 건너뜀 | 최종 확인일 |
|---|---|---:|---:|---:|---|
| 단위 테스트 | .NET 10 | 2 | 0 | 0 | 2027-01-01 |
| 통합 테스트 | .NET 10 | 2 | 0 | 0 | 2027-01-01 |
| 브라우저 테스트 | .NET 10 | — | — | — | — |

### 초기 테스트 검증 (2026-12-31)

두 xUnit 프로젝트는 `net10.0`만 대상으로 하며 각각 `SeleniumBase.csproj`를 직접 참조한다.
라이브러리의 세 빌드 대상 모두에서 테스트 패키지가 직접 또는 간접 의존성에 포함되지 않음을 확인했다.

- [AssemblyTests.cs](../../dotnet/tests/SeleniumBase.UnitTests/AssemblyTests.cs)는 DLL의 어셈블리 이름이 `SeleniumBase`이고 버전이 `0.0.0.0`이 아닌지 확인한다.
- [LibraryLoadingTests.cs](../../dotnet/tests/SeleniumBase.IntegrationTests/LibraryLoadingTests.cs)는 이름으로 로드한 DLL이 테스트 출력 폴더에 있고 대상 프레임워크가 .NET 10인지 확인한다.

라이브러리를 참조하기 전에는 4건 모두 DLL을 찾지 못해 실패했다. 참조를 추가한 뒤 세 대상의 라이브러리와 두 테스트 프로젝트가 Release 빌드에 성공했다. 경고와 오류는 각각 0건이었다.
`dotnet/`에서 다음 검사를 통과했다.

| 검사 | 결과 |
|---|---|
| `dotnet test SeleniumBase.NET.sln -c Release --no-build --list-tests` | 단위 2건, 통합 2건 검색 |
| [개발 및 테스트 지침](09-development-guidelines.md#4-빌드-및-테스트-명령어)에 따른 프로젝트별 실행 | 각 2건 통과 |
| `dotnet test SeleniumBase.NET.sln -c Release --no-build` | 전체 4건 통과, 실패 및 건너뜀 0건 |
| `dotnet format SeleniumBase.NET.sln --no-restore --verify-no-changes` | 코드 스타일 검사 통과 |

.NET 10 SDK의 기본 `dotnet test` 명령과 xUnit의 기본 실행 설정이 충돌해 두 테스트 프로젝트에만 `IsTestingPlatformApplication=false`를 설정했다.
이에 따라 VSTest가 `xunit.runner.visualstudio`를 사용한다. 이 환경에서는 `VSTEST_ARTIFACTS_DIRECTORY`가 지정되지 않아 VSTest가 사용자 전용 임시 폴더를 사용한다는 안내가 출력됐다.

### 사용 예제 실행 검증 (2027-01-01)

솔루션에 네 번째 프로젝트로 `net10.0` 콘솔 예제를 등록했다. [Program.cs](../../dotnet/samples/SeleniumBase.Samples/Program.cs)는 `SeleniumBase`를 이름으로 로드해 어셈블리 정보와 실행 중인 .NET 런타임을 출력한다.
예제는 `SeleniumBase.csproj`만 직접 참조한다. 테스트 패키지를 포함한 외부 NuGet 의존성은 없다.

`dotnet/`에서 [Release 빌드](09-development-guidelines.md#4-빌드-및-테스트-명령어) 후 다음 명령으로 실행한다.

```bash
dotnet run --project samples/SeleniumBase.Samples -c Release -f net10.0 --no-build
```

| 검사 | 확인 결과 |
|---|---|
| 정상 실행 | `SeleniumBase` 버전 `1.0.0.0`, 대상 `.NETCoreApp,Version=v10.0`, 런타임 `.NET 10.0.16` 출력 후 종료 코드 0 반환 |
| DLL 누락 | 라이브러리가 없는 `obj/` 경로의 예제를 별도로 실행해 표준 오류 출력과 종료 코드 1 확인 |
| 솔루션 전체 | Release 빌드 경고·오류 0건, 기존 단위·통합 테스트 4건 및 코드 스타일 검사 통과 |

Step 6과 Step 7에서는 솔루션 내부의 프로젝트 참조와 DLL 로드를 검증했다. 실제 Chrome 세션과 외부 프로젝트에서의 DLL 독립 사용(V08)은 아직 검증하지 않았다.

### 검증 원칙

- 모든 빌드는 .NET 10 SDK를 사용한다.
- 런타임 검증 및 테스트는 .NET 10에서만 수행한다.
- 실제 실행한 테스트 결과만 기록한다.
- 하위 프레임워크의 빌드 성공과 런타임 호환성 검증을 구분한다.

## 6. 미해결 이슈 및 제약사항

| 번호 | 관련 기능 ID | 문제 내용 | 영향 | 상태 |
|---|---|---|---|---|
| 01 | V07 | `netstandard2.0`의 기본 C# 7.3보다 높은 C# 10 지정은 Microsoft 공식 지원 범위 밖이다. | 현재 SDK에서 빌드에 성공했으며 하위 런타임 실행 호환성은 검증하지 않았다. | SDK 변경 시 재확인 |

이슈가 발생하면 다음 내용을 기록한다.

- 발생 원인 및 재현 조건
- 영향을 받는 기능
- 현재까지 확인한 내용
- 해결 방향 및 추가 검토 사항
- 해결 여부

## 7. 주요 설계 결정

| 번호 | 결정 사항 | 결정 근거 |
|---|---|---|
| D01 | Google Chrome 전용 지원 | 개발 범위 집중 및 유지보수 비용 절감 |
| D02 | DLL 라이브러리 형태 | 다른 C# 프로젝트에서 재사용 |
| D03 | CDP 및 UC Mode 최우선 | 핵심 사용 목적 충족 |
| D04 | Pure CDP Mode 지원 | ChromeDriver 독립 실행 지원 |
| D05 | .NET 10 SDK 사용 | 개발 환경 통일 |
| D06 | 멀티 타기팅 적용 | 기존 .NET 프로젝트 호환성 확보 |
| D07 | .NET 10에서만 테스트 | 검증 환경 단일화 |
| D08 | Python 런타임 의존성 제거 | C# 환경에서 독립 실행 |
| D09 | 비동기 API 기본 적용 | 브라우저 및 네트워크 작업의 비동기 처리 |
| D10 | 동일 저장소의 `dotnet/`에 C# 솔루션과 개발 설정 분리 | 기존 Python 원본, 예제 및 포팅 도구의 경로 보존 |
| D11 | `netstandard2.0`에만 C# 10 지정 | 세 대상에 nullable 참조 형식과 암시적 전역 using을 공통 적용 |

기존 설계 결정이 변경되면 변경 사유와 영향을 기록한다.

## 8. 개발 이력

최신 이력을 상단에 기록한다.

| 날짜 | 작업 내용 | 관련 커밋 |
|---|---|---|
| 2027-01-01 | Phase 1 Step 7 완료 · 콘솔 예제 등록, .NET 10에서 DLL 로드 성공·실패 처리와 전체 빌드·테스트·코드 스타일 확인 | — |
| 2026-12-31 | Phase 1 Step 6 완료 · 단위·통합 테스트 프로젝트 등록, .NET 10에서 초기 테스트 4건 및 코드 스타일 검사 통과 | `71cc21d4` |
| 2026-12-31 | Phase 1 Step 5 완료 · C# 코딩 규칙 설정, 임시 코드 검증, 솔루션 스타일 검사 및 세 대상의 Release 빌드 확인 | `97c45fd4` |
| 2026-12-31 | Phase 1 Step 4 완료 · NuGet 패키지 중앙 관리 적용, 테스트 패키지 복원 및 세 대상의 Release 빌드 확인 | `20e64e9a` |
| 2026-12-30 | Phase 1 Step 3 완료 · 멀티 타기팅과 공통 빌드 설정 적용, 세 대상의 Release DLL·XML 확인 | `96167702` |
| 2026-12-30 | Phase 1 Step 5 중 Git 제외 설정 선행 완료 · `dotnet/`의 빌드·테스트 결과물, Visual Studio 개인 설정, NuGet 패키지 제외 | `bc77eed7` |
| 2026-12-30 | Phase 1 Step 2 완료 · 솔루션 및 클래스 라이브러리 생성, .NET 10 Release 빌드 확인 | `bc77eed7` |
| 2026-12-30 | Phase 1 Step 1 완료 · .NET 10 SDK 설치, SDK 선택 설정 및 NuGet 접근 확인 | `bc77eed7` |
| 2026-12-29 | C# 솔루션 루트를 `dotnet/`으로 확정하고 Phase 1 계획과 빌드 경로 갱신 | `5720abe1` |
| 2026-12-29 | 개발 진행 현황 문서 및 관리 지침 추가 | `66a4273c` |
| 2026-12-29 | Codex 파일 변경 사전 승인 정책 추가 | `431c8dba` |
| 2026-12-29 | 아키텍처, 코딩 컨벤션 및 개발 지침 작성 | `92cef6cd` |
| 2026-12-29 | Chrome 전용 CDP·UC 중심 개발 범위 재선정 | `d329b77e` |
| 2026-12-22 | 기존 기능 목록화 및 포팅 우선순위 분석 | `8ae66284` |

## 9. 다음 작업

### 현재 상태

Phase 1의 모든 항목을 완료했다. 라이브러리, 단위·통합 테스트, 콘솔 예제를 한 솔루션에서 빌드할 수 있다. Phase 2와 P0 기능 구현은 아직 시작하지 않았다.

### 다음 개발 대상

**Phase 2 · 브라우저 공개 API 및 옵션 설계**

1. [MVP 개발 범위](06-mvp-scope.md)의 브라우저 시작·종료(`01-001`) 인수 조건과 기존 Python 구현을 확인한다.
2. Chrome 세션 생성과 종료, 예외·취소 시 라이브러리가 소유한 자원의 정리 방법을 설계한다.
3. 연결 상태 확인(`01-004`)과 기본 실행 옵션(`02-001`)을 공개 API에 어떻게 반영할지 정리한다.

### 다음 작업 시 참고 문서

- [프로젝트 아키텍처](08-architecture.md)
- [개발 및 테스트 지침](09-development-guidelines.md)
- [멀티 타기팅 및 호환성](10-compatibility.md)

### 작업 재개 시 유의사항

- 이 작업 공간에서는 셸 시작 설정을 변경하지 않았다. 새 셸에서는 저장소 루트에서 아래와 같이 SDK와 NuGet 임시 경로를 설정한다. 다른 환경에서는 해당 환경에 설치한 .NET 10 SDK를 사용한다.

```bash
cd dotnet
export DOTNET_ROOT=/workspace/.dotnet
export PATH="$DOTNET_ROOT:$PATH"
export DOTNET_CLI_HOME="$DOTNET_ROOT/cli-home"
export TMPDIR="$DOTNET_CLI_HOME/tmp"
dotnet --version
```

- 기존 Python 소스와 예제는 원래 위치에 유지한다. 포팅 문서와 분석 도구는 저장소 루트의 `docs/porting/`과 `tools/porting/`에서 관리한다.
- CDP Mode 및 UC Mode의 C# 기술 검증은 수행되지 않았다.
- 파일 변경 전 사용자 승인을 받아야 한다.

## 10. 문서 관리 원칙

- 개발 작업 시작 전 현재 진행 상황을 확인한다.
- 기능 ID를 기준으로 구현 및 검증 상태를 관리한다.
- 구현 완료와 검증 완료를 구분한다.
- 작업 종료 또는 중단 시 다음 작업과 미해결 사항을 기록한다.
- 실제 확인된 결과만 기록한다.
- 동일한 내용을 여러 문서에 중복 작성하지 않는다.
- 기능 범위와 인수 조건은 `06-mvp-scope.md`를 기준으로 한다.
- 사용자 승인 후 개발 진행 문서를 갱신한다.
