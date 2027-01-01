# Selenium .NET 재사용 검토

Phase 0에서 Selenium 4 계열의 공식 .NET API 문서를 바탕으로 재사용 범위를 조사했습니다. 당시에는 C# 코드를 컴파일하거나 Selenium .NET 버전별 동작을 시험하지 않았습니다. Python 패키지의 버전 번호는 .NET 패키지 선택과 독립적입니다.

Phase 1에서는 세 대상 프레임워크로 라이브러리를 빌드하고 .NET 10에서 DLL 로드를 확인했습니다. 이때 라이브러리에 `Selenium.WebDriver`를 추가하지 않았으므로 아래 API의 실제 연동은 별도 검증이 필요합니다. [빌드 및 테스트 현황](11-development-progress.md#5-빌드-및-테스트-현황)

기본 제공은 표준 API로 주요 동작을 수행할 수 있는 경우, 부분 제공은 별도 기본값·대기·상태 관리 등이 필요한 경우입니다. 미제공은 Selenium .NET에 동일한 고수준 기능이 없다는 뜻입니다. 확인 필요는 대상 엔진이나 버전 검증이 남은 기능입니다.

## Chrome 전용 DLL의 두 실행 경로

호출 프로젝트는 하나의 세션 API로 탐색·대기·조회·클릭을 수행합니다. 아래 표의 Selenium .NET 지원 여부는 WebDriver를 사용하는 경로 기준입니다. 독립 CDP의 구현 가능성은 별도로 검증합니다.

| 기능 | 재사용 범위 | 별도 검증 |
| --- | --- | --- |
| 14-002 명령·이벤트 | ChromeDriver의 CDP 명령과 DevTools 세션 | 명령 응답, 이벤트 구독·해제, Chrome 버전 호환성 |
| 15-001 UC Mode | Chrome 옵션과 일반 WebDriver 조작 | Selenium .NET에 UC 전용 API가 없어 실행·연결 해제·복구를 별도 검증 |
| 14-001 UC에서 CDP 전환 | 기존 탭의 탐색·조회 동작 | 같은 탭과 문서 상태 유지, 재연결 시 이벤트 중복 방지 |
| 14-003 Pure CDP | 공통 모델·시간 제한·수집 규칙 | ChromeDriver 없는 연결, 탭 선택, 명령 처리와 자원 정리 |

원본에서 [UC 연계와 독립 실행](../../examples/cdp_mode/ReadMe.md)은 서로 다른 시작 방식입니다. ChromeDriver에서 CDP 명령 하나를 실행할 수 있다는 사실만으로 독립 실행이나 [UC Mode](../../help_docs/uc_mode.md) 호환성을 판단할 수 없습니다.

## WebDriver 경로에서 재사용할 부분

1. ChromeDriver 사용 시 ChromeOptions와 [Selenium Manager](https://www.selenium.dev/documentation/selenium_manager/)의 적용 범위를 확인합니다.
2. By.CssSelector와 By.XPath를 사용합니다. 선택자 판별, 조건별 제한 시간, stale 요소 재조회는 래퍼에서 처리합니다. 암시적 대기와 명시적 대기를 중첩하지 않습니다.
3. IWebElement.Clear와 SendKeys를 조합해 교체와 추가를 구분합니다. Click이 이미 전달됐는지 불명확하면 중복 제출을 막기 위해 자동 재클릭하지 않습니다.
4. IJavaScriptExecutor와 ITargetLocator는 표준 API를 사용하고 문서 준비·창 핸들·탭 복귀 조건만 추가합니다. 프레임 전환과 대화상자 조작은 P1입니다.

## 전체 대조

| ID | 기능 | 기본 지원 | 관련 API 또는 기술 | 추가 동작과 제약 |
| --- | --- | --- | --- | --- |
| 01-001 | 브라우저 시작·종료 | 부분 제공 | Chrome.ChromeDriver | 호출 프로젝트가 Chrome 세션을 만들고 예외·취소 시에도 자신이 연 자원만 정리 |
| 01-002 | 드라이버 설치·버전 확인 | 부분 제공 | Selenium Manager | Chrome 버전 호환 실패는 즉시 알려주되 별도 설치·업데이트 관리 화면은 생략 |
| 01-003 | 브라우저 종류 선택 | 기본 제공 | DriverOptions | 지원 브라우저를 Google Chrome으로 고정해 타 브라우저 선택과 호환 계층 제외 |
| 01-004 | 연결 상태 확인 | 부분 제공 | IWebDriver / CDP 세션 | UC 연결과 CDP 채널의 상태를 별개로 확인해 잘못된 대상에 명령을 보내지 않도록 처리 |
| 01-005 | 기본 WebDriver 접근 | 기본 제공 | IWebDriver | 기본 동작은 공통 API로 처리하고 WebDriver 전용 접근은 독립 CDP에 제공할 수 없어 후순위 |
| 02-001 | 기본 실행 옵션 | 부분 제공 | Chrome.ChromeOptions | Chrome 실행 경로와 화면 표시 여부를 호출 프로젝트가 지정 |
| 02-002 | 창 크기·위치 | 부분 제공 | IWindow | 반응형 화면에서 크기 재현이 필요할 때 추가 |
| 02-003 | 프로필·확장 프로그램 | 부분 제공 | Chrome.ChromeOptions | 반복 방문에 유용한 프로필 경로를 우선하고 확장 프로그램 설치 자동화는 후순위 |
| 02-004 | 브라우저별 고급 옵션 | 부분 제공 | Chrome.ChromeOptions | Chrome 전용 고급 환경설정은 실제 사이트 요구가 있을 때 추가 |
| 02-005 | 언어·사용자 에이전트 | 부분 제공 | Chrome.ChromeOptions | 다국어 페이지에서 지역별 결과가 필요한 경우에 적용 |
| 02-006 | 시작 속도·렌더링 조정 | 부분 제공 | DriverOptions | 리소스 로딩 최적화는 수집 결과 누락 위험을 검증한 후 도입 |
| 03-001 | URL 이동 | 부분 제공 | INavigation.GoToUrl | 목록·상세·다음 페이지로 이동하고 호출자에게 최종 주소를 제공 |
| 03-002 | 이력 이동·새로고침 | 기본 제공 | INavigation | 목록 복귀나 수동 갱신이 필요한 페이지에서 유용 |
| 03-003 | HTML 직접 로딩 | 부분 제공 | IJavaScriptExecutor | 로컬 테스트에는 유용하나 일반 수집은 URL 탐색으로 시작 |
| 04-001 | 단일 요소 검색 | 부분 제공 | ISearchContext.FindElement | 두 실행 경로에서 CSS와 XPath로 같은 요소를 조회 |
| 04-002 | 여러 요소 검색 | 부분 제공 | ISearchContext.FindElements | 반복되는 목록·표의 모든 행을 문서 순서로 수집하고 빈 목록을 구분 |
| 04-003 | 확장 선택자·변환 | 미제공 | — | 텍스트 포함 문법과 선택자 변환은 편의 기능으로 추가 검토 |
| 04-004 | Shadow DOM 탐색 | 부분 제공 | IWebElement.GetShadowRoot | 웹 컴포넌트 사용 페이지의 탐색을 보완 |
| 04-005 | 요소 상태 확인 | 부분 제공 | IWebElement.Displayed | 가시성·활성화 상태로 다음 페이지 이동과 추가 로딩 가능 여부를 판단 |
| 05-001 | 기본 클릭 | 부분 제공 | IWebElement.Click | 더 보기·검색·페이지 이동 버튼을 한 번씩 조작하고 결과 변화는 조건으로 대기 |
| 05-002 | 조건·순서별 클릭 | 부분 제공 | IWebElement.Click | 반복 클릭과 조건부 클릭은 기본 클릭 및 상태 조회의 조합으로도 가능 |
| 05-003 | 링크 검색·클릭 | 부분 제공 | By.LinkText | 링크 텍스트 기반 클릭은 URL 추출과 CSS 검색으로 대체 가능 |
| 05-004 | 텍스트 교체 | 부분 제공 | IWebElement.Clear + SendKeys | 검색어와 필터 값을 교체해 수집 대상 지정 |
| 05-005 | 텍스트 추가·키 전송 | 부분 제공 | IWebElement.SendKeys | 기본 검색은 값 교체와 제출로 처리하고 글자 추가·개별 키 전송은 이후 지원 |
| 05-006 | 지우기·포커스·제출 | 부분 제공 | IWebElement.Clear / Submit | 명시적인 포커스와 개별 제출은 기본 폼 조작을 보완 |
| 05-007 | 체크박스·라디오 | 부분 제공 | IWebElement.Selected | 필터가 체크박스인 페이지의 중복 클릭 방지 |
| 05-008 | 드롭다운 | 부분 제공 | Support.UI.SelectElement | 표준 select 기반 필터에 필요한 별도 편의 API |
| 06-001 | 복합 마우스 조작 | 부분 제공 | Interactions.Actions | 호버·드래그로 메뉴를 여는 페이지의 추가 동작 |
| 06-002 | 스크롤 | 부분 제공 | Interactions.Actions | 지연 로딩 목록을 스크롤하여 다음 항목을 노출 |
| 06-003 | 방향키·단축키 | 기본 제공 | Interactions.Actions | 방향키와 조합키 기반 UI를 사용할 때 추가 |
| 06-004 | 데스크톱 좌표·입력 | 미제공 | — | OS 입력은 헤드리스 DLL의 공통 동작에서 제외 |
| 07-001 | 제한 시간·실패 처리 | 부분 제공 | Support.UI.WebDriverWait | 비동기 호출의 취소·제한 시간과 실패한 작업을 호출자가 구분 |
| 07-002 | 요소 자동 대기·재탐색 | 부분 제공 | Support.UI.WebDriverWait | 페이지 재렌더링 시 갱신된 요소를 찾고 클릭·입력 중복 실행 방지 |
| 07-003 | 텍스트·속성·복합 대기 | 부분 제공 | Support.UI.WebDriverWait | 문구·속성·목록 개수의 변화로 AJAX 갱신 완료와 빈 결과를 판별 |
| 07-004 | 페이지 준비 대기 | 부분 제공 | ITimeouts.PageLoad | 탐색 종료와 동적 콘텐츠 준비를 구분해 빈 목록의 조기 반환을 예방 |
| 07-005 | 프레임워크별 대기 | 미제공 | — | 프레임워크 전용 대기 대신 공통 조건 대기를 사용 |
| 07-006 | 고정 지연 | 미제공 | — | 정해진 지연은 호출 측의 .NET 시간 함수로 처리 |
| 08-001 | 페이지 정보·소스 | 부분 제공 | IWebDriver.Title / Url / PageSource | 결과의 출처와 재처리를 위해 현재 URL·제목·렌더링된 HTML 반환 |
| 08-002 | 요소 텍스트 | 부분 제공 | IWebElement.Text | 표·목록에서 보이는 텍스트와 전체 노드 내용을 구분해 수집 |
| 08-003 | 속성·프로퍼티·값 | 부분 제공 | IWebElement.GetDomAttribute / GetDomProperty | href·src·data 속성과 폼의 현재 프로퍼티를 구분해 수집 |
| 08-004 | HTML 파싱·링크 수집 | 부분 제공 | ISearchContext / System.Uri | 페이지의 링크를 절대 URL로 변환하고 중복을 제거해 호출 프로젝트에 반환 |
| 09-001 | 스크립트 실행 | 기본 제공 | IJavaScriptExecutor.ExecuteScript | 동적 콘텐츠를 조회하는 스크립트의 인수와 반환값을 공통 API로 전달 |
| 09-002 | 비동기 스크립트 | 기본 제공 | IJavaScriptExecutor.ExecuteAsyncScript | 페이지 내부 콜백 완료 대기 기능이며 DLL 메서드의 비동기 호출과 별개 |
| 09-003 | DOM 조작 | 부분 제공 | IJavaScriptExecutor | 수집 원문 변경을 피하기 위해 직접 DOM 수정 도구는 선택 기능으로 유지 |
| 09-004 | 스크립트 클릭·입력 | 부분 제공 | IJavaScriptExecutor | 일반 클릭과 이벤트 순서가 달라 명시적 요청이 있을 때만 도입 |
| 09-005 | 외부 코드·스타일 삽입 | 미제공 | — | 외부 스크립트와 스타일 주입은 일반 수집에 불필요 |
| 10-001 | 창·탭 전환 | 부분 제공 | ITargetLocator.Window / NewWindow | 목록 탭을 유지하며 상세 탭의 결과를 수집한 뒤 원래 탭으로 복귀 |
| 10-002 | 프레임 전환 | 부분 제공 | ITargetLocator.Frame | 수집 대상이 프레임 안에 있는 사이트에서 추가 |
| 10-003 | 대화상자 처리 | 부분 제공 | ITargetLocator.Alert / IAlert | 예상치 못한 대화상자는 오류로 알리고 직접 수락·취소 기능은 후속 지원 |
| 10-004 | 프레임 내용 복제 | 미제공 | — | 프레임 내용 복제는 원본 상태와 다를 수 있어 제외 |
| 11-001 | 쿠키 관리 | 부분 제공 | ICookieJar | 동일 세션에서 페이지를 오갈 때 도메인별 쿠키 상태를 유지하고 제어 |
| 11-002 | 웹 저장소 | 부분 제공 | IJavaScriptExecutor | 저장소를 직접 조회해야 하는 사이트를 위한 보완 기능 |
| 11-003 | 세션 재사용 | 부분 제공 | IWebDriver | 한 세션에서 반복 탐색은 기본 지원하고 별도 작업 간 세션 재사용은 후속 검토 |
| 11-004 | 일회용 인증 코드 | 미제공 | — | 인증 흐름은 호출 프로젝트의 계정 정책에 맡김 |
| 12-001 | 파일 다운로드 | 부분 제공 | Chrome.ChromeOptions | 파일 자체가 수집 대상일 때 경로 지정과 완료 확인을 추가 |
| 12-002 | 파일 업로드 | 부분 제공 | IWebElement.SendKeys | 업로드가 필요한 폼 자동화에 한정 |
| 12-003 | PDF 출력·내용 확인 | 부분 제공 | WebDriver.Print / PDF 파서 | PDF 텍스트 분석은 별도 파서의 영역 |
| 12-004 | 로컬 파일 입출력 | 미제공 | — | 일반 파일 입출력은 호출 프로젝트의 System.IO 사용 |
| 13-001 | 프록시 설정 | 부분 제공 | Proxy | 조직의 네트워크 구성이 필요할 때 Chrome 프록시 설정 검토 |
| 13-002 | 네트워크·콘솔 관찰 | 부분 제공 | Chromium.ChromiumDriver / CDP 이벤트 | 요청과 응답의 URL·상태·완료 이벤트를 연결해 동적 목록의 로딩과 오류를 관찰 |
| 13-003 | 링크 상태 검사 | 미제공 | — | 별도 HTTP 상태 검사는 수집기 정책에 따라 수행 |
| 13-004 | 콘텐츠 필터링 | 미제공 | — | 콘텐츠 필터 변경은 페이지 결과를 바꿀 수 있어 제외 |
| 13-005 | 방문·참조 시뮬레이션 | 미제공 | — | 일반 자동화 시나리오에 포함되지 않는 부가 도구 |
| 14-001 | CDP 모드 시작·전환 | 확인 필요 | WebDriver와 CDP 세션 간 전환 | 같은 Chrome 탭과 페이지 상태를 유지하며 UC 세션에서 CDP 제어로 전환 |
| 14-002 | CDP 명령·이벤트 | 부분 제공 | Chromium.ChromiumDriver.ExecuteCdpCommand / DevTools 세션 | 명령 응답과 비동기 이벤트를 분리해 두 실행 경로에서 재사용 |
| 14-003 | 독립 CDP 브라우저·탭 | 미제공 | — | ChromeDriver 없이 Chrome에 연결해 탐색과 수집을 수행하는 독립 경로 |
| 15-001 | UC 실행·연결 관리 | 미제공 | — | UC 세션 실행·연결 해제·재연결 및 종료의 호환성부터 검증 |
| 15-002 | 특수 페이지 상호작용 | 확인 필요 | — | 특정 사이트의 특수 상호작용은 UC 세션 관리와 분리해 제외 |
| 16-001 | 모바일 환경 에뮬레이션 | 부분 제공 | Chromium.ChromiumOptions | 모바일 화면 수집이 필요할 때 Chrome 에뮬레이션 검토 |
| 16-002 | 위치·시간대 설정 | 확인 필요 | Chromium.ChromiumDriver | 지역·시간대별 테스트는 선택 기능 |
| 17-001 | 요소·텍스트 검증 | 부분 제공 | Support.UI.WebDriverWait | 결과 검증은 DLL을 호출하는 프로젝트의 테스트 도구에서 수행 |
| 17-002 | 페이지·값 검증 | 미제공 | — | 일반 값과 페이지 검증은 호출자 책임 |
| 17-003 | 지연 검증 | 미제공 | — | 지연 검증 보고는 테스트 프레임워크 영역 |
| 17-004 | HTML 품질 검사 | 미제공 | — | HTML 품질 검사는 데이터 조회와 분리 |
| 18-001 | 스크린샷 | 부분 제공 | ITakesScreenshot | 수집 실패를 진단하기 위한 선택적 화면 캡처 |
| 18-002 | 시각 회귀 검사 | 미제공 | — | 시각적 회귀 테스트 도구는 제외 |
| 19-001 | 실패 증거·로그 | 부분 제공 | IWebDriver.PageSource | 상세 실패 로그는 선택적 콜백으로 제공하고 파일 저장은 호출자에게 위임 |
| 19-002 | 대시보드·보고서 | 미제공 | — | 테스트 결과 대시보드와 보고서는 DLL에서 제외 |
| 20-001 | 테스트 생명주기·픽스처 | 미제공 | — | pytest·nose·unittest와 같은 테스트 실행기 및 픽스처는 DLL에 포함하지 않음 |
| 20-002 | BDD 및 Gherkin | 미제공 | — | BDD 문법으로 테스트를 실행하는 기능은 제외 |
| 20-003 | 수동 검증·MasterQA | 미제공 | — | 사람의 확인이 필요한 테스트 전용 흐름 제외 |
| 20-004 | 테스트 디버그·실행 제어 | 미제공 | — | 테스트 실행기의 디버깅 옵션은 제외 |
| 20-005 | 호출 빈도·실행 시간 데코레이터 | 미제공 | — | 호출 빈도와 작업 일정은 소비 프로젝트가 조절 |
| 21-001 | 복수 드라이버·병렬 실행 | 부분 제공 | IWebDriver | 복수 세션 동시 작업은 단일 세션의 안정성 확인 후 도입 |
| 21-002 | Grid·원격 실행 | 부분 제공 | Remote.RemoteWebDriver | 우선 로컬 Chrome을 지원하므로 분산 실행용 Grid는 제외 |
| 22-001 | 녹화·코드 생성 | 미제공 | — | 녹화와 코드 생성 도구는 DLL 배포 대상에서 제외 |
| 22-002 | GUI 실행기 | 미제공 | — | Commander와 Behave GUI는 별도 데스크톱 제품 영역 |
| 22-003 | 프로젝트·객체 생성 | 미제공 | — | 테스트 틀과 페이지 객체 코드 생성은 개발 편의 기능 |
| 22-004 | CasePlans | 미제공 | — | 마크다운 기반 테스트 케이스 관리는 실행과 분리 |
| 23-001 | 프레젠테이션 | 미제공 | — | 슬라이드 작성 및 발표는 자동화 라이브러리의 기본 흐름 밖 |
| 23-002 | 차트 | 미제공 | — | 차트 데이터와 시각화는 분석 도구 영역 |
| 23-003 | 사이트 투어 | 미제공 | — | 화면 안내 단계를 제작하고 재생하는 보조 기능 |
| 23-004 | 입력 대화상자 | 미제공 | — | 사용자에게 직접 입력을 받는 대화형 실행 전용 |
| 23-005 | 데모·강조·메시지 | 미제공 | — | 데모와 화면 강조는 크롤링 결과에 필요하지 않음 |
| 24-001 | MCP 도구 | 미제공 | — | 외부 에이전트용 MCP 서버는 참조 DLL의 범위 밖 |
| 24-002 | Playwright 연동 | 미제공 | — | 별도 Playwright 런타임과의 연동은 제외 |
| 24-003 | DB·S3 결과 저장 | 미제공 | — | 수집 데이터 저장과 인증은 호출 프로젝트의 책임 |
| 24-004 | CI·컨테이너 연동 | 미제공 | — | 배포 파이프라인 예제는 제품 기능에서 제외 |
| 25-001 | 다국어 API | 미제공 | — | 번역 메서드는 원본과 동작이 겹치고 언어별 관리 비용이 큼 |
| 25-002 | CLI·도움말 | 미제공 | — | 호출 프로젝트가 DLL을 직접 참조하므로 별도 CLI와 도움말 제외 |
| 25-003 | 설정·사용자 변수 | 미제공 | — | 필수 Chrome 옵션은 공개 API에서 전달하고 파일 기반 환경설정은 선택 기능 |
| 25-004 | 문자열 난독화 | 미제공 | — | 기존 문자열 호환에만 쓰이며 비밀정보 관리는 별도 처리 |
| 25-005 | 내부 지원·호환 도구 | 미제공 | — | 리소스·플랫폼·서식·호환 보조 코드는 상위 동작 단위로 재검토 |

## 확인한 공식 .NET 레퍼런스

[IWebDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IWebDriver.html) · [IWebElement](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IWebElement.html) · [ISearchContext](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ISearchContext.html) · [By](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.By.html) · [INavigation](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.INavigation.html) · [ITargetLocator](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ITargetLocator.html) · [IAlert](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IAlert.html) · [IJavaScriptExecutor](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IJavaScriptExecutor.html) · [Interactions.Actions](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Interactions.Actions.html) · [ICookieJar](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ICookieJar.html) · [ITakesScreenshot](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ITakesScreenshot.html) · [IWindow](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IWindow.html) · [Chrome.ChromeDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Chrome.ChromeDriver.html) · [Chrome.ChromeOptions](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Chrome.ChromeOptions.html) · [Chromium.ChromiumOptions](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Chromium.ChromiumOptions.html) · [Chromium.ChromiumDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Chromium.ChromiumDriver.html) · [Remote.RemoteWebDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Remote.RemoteWebDriver.html) · [Support.UI.SelectElement](https://www.selenium.dev/selenium/docs/api/dotnet/support/OpenQA.Selenium.Support.UI.SelectElement.html) · [Support.UI.WebDriverWait](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Support.UI.WebDriverWait.html) · [ITimeouts](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ITimeouts.html) · [WebDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.WebDriver.html) · [DriverOptions](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.DriverOptions.html) · [Proxy](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Proxy.html)

Python의 기본 Selenium 사용 예와 래퍼 사용 예는 [마이그레이션 예제](../../examples/migration/raw_selenium/ReadMe.md)에서 비교할 수 있습니다.
