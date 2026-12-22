# Selenium .NET 재사용 검토

Selenium 4 계열의 공식 .NET API 문서를 기준으로 조사했습니다. Python 패키지의 버전 번호는 .NET 패키지 선택과 독립적입니다. 이 단계에서는 C# 코드 컴파일과 버전별 동작 검증을 수행하지 않았습니다.

기본 제공은 표준 API로 주요 동작을 수행할 수 있는 경우, 부분 제공은 별도 기본값·대기·상태 관리 등이 필요한 경우입니다. 미제공은 Selenium .NET에 동일한 고수준 기능이 없다는 뜻입니다. 확인 필요는 대상 엔진이나 버전 검증이 남은 기능입니다.

## 첫 버전의 재사용 경계

1. ChromeDriver와 ChromeOptions로 세션을 열고 종료 시 Quit과 Dispose로 자원을 정리합니다. 일반 드라이버 탐색은 [Selenium Manager](https://www.selenium.dev/documentation/selenium_manager/)에 맡깁니다.
2. By.CssSelector와 By.XPath를 사용합니다. 선택자 판별, 조건별 제한 시간, stale 요소 재조회는 래퍼에서 처리합니다. 암시적 대기와 명시적 대기를 중첩하지 않습니다.
3. IWebElement.Clear와 SendKeys를 조합해 교체와 추가를 구분합니다. Click이 이미 전달됐는지 불명확하면 중복 제출을 막기 위해 자동 재클릭하지 않습니다.
4. IJavaScriptExecutor와 ITargetLocator는 표준 API를 사용하고 문서 준비·창 핸들·프레임·경고 대기 조건만 추가합니다. Chromium 전용 CDP 연결은 별도의 검토 대상입니다.

## 전체 대조

| ID | 기능 | 기본 지원 | 관련 API 또는 기술 | 추가 동작과 제약 |
| --- | --- | --- | --- | --- |
| 01-001 | 브라우저 시작·종료 | 부분 제공 | Chrome.ChromeDriver | 세션을 생성하고 오류가 나도 Quit으로 정리하는 모든 흐름의 출발점 |
| 01-002 | 드라이버 설치·버전 확인 | 부분 제공 | Selenium Manager | 기본 자동 관리에 맡기고 별도 설치 명령과 버전 지정은 호환 문제가 생길 때 검토 |
| 01-003 | 브라우저 종류 선택 | 기본 제공 | DriverOptions | 첫 검증은 Chromium에서 진행하고 타 브라우저별 차이는 후속 검증 |
| 01-004 | 연결 상태 확인 | 부분 제공 | IWebDriver | 세션이 살아 있는지 진단하는 보조 기능 |
| 01-005 | 기본 WebDriver 접근 | 기본 제공 | IWebDriver | 래퍼가 지원하지 않는 표준 동작은 원본 드라이버를 통해 직접 사용 |
| 02-001 | 기본 실행 옵션 | 부분 제공 | Chrome.ChromeOptions | 창 표시와 헤드리스 실행을 구분해 동일한 시나리오를 실행 |
| 02-002 | 창 크기·위치 | 부분 제공 | IWindow | 화면 크기와 좌표를 읽고 창을 배치해 반응형 페이지 재현 |
| 02-003 | 프로필·확장 프로그램 | 부분 제공 | Chrome.ChromeOptions | 프로필 경로와 확장 로딩은 환경별 설치 및 정리 비용이 발생 |
| 02-004 | 브라우저별 고급 옵션 | 부분 제공 | DriverOptions | 엔진 인수와 권한 등의 특수 설정은 브라우저별로 검증 |
| 02-005 | 언어·사용자 에이전트 | 부분 제공 | Chrome.ChromeOptions | 지역화와 클라이언트 식별 정보 설정 및 조회 |
| 02-006 | 시작 속도·렌더링 조정 | 부분 제공 | DriverOptions | 이미지나 스크립트 로딩 조정은 페이지 동작을 바꿀 수 있어 별도 검증 |
| 03-001 | URL 이동 | 부분 제공 | INavigation.GoToUrl | 주소를 정규화하고 문서 준비를 기다려 다음 조작을 안정화 |
| 03-002 | 이력 이동·새로고침 | 기본 제공 | INavigation | 뒤로·앞으로·새로고침은 표준 탐색 API로 처리 |
| 03-003 | HTML 직접 로딩 | 부분 제공 | IJavaScriptExecutor | 문자열 또는 로컬 HTML로 테스트 페이지를 구성하는 보조 경로 |
| 04-001 | 단일 요소 검색 | 부분 제공 | ISearchContext.FindElement | CSS 기본값과 XPath 자동 판별을 지원하고 단일 요소를 반환 |
| 04-002 | 여러 요소 검색 | 부분 제공 | ISearchContext.FindElements | 목록 수집에 필요한 전체 결과와 가시 요소 필터를 구분 |
| 04-003 | 확장 선택자·변환 | 미제공 | — | 텍스트 포함 선택자와 CSS 및 XPath 변환은 별도 구문 분석 필요 |
| 04-004 | Shadow DOM 탐색 | 부분 제공 | IWebElement.GetShadowRoot | 경계마다 검색 컨텍스트를 바꾸는 복합 선택자 지원 |
| 04-005 | 요소 상태 확인 | 부분 제공 | IWebElement.Displayed | 존재와 가시성·활성화·선택 상태를 구분해 조건 분기에 사용 |
| 05-001 | 기본 클릭 | 부분 제공 | IWebElement.Click | 가시성과 활성화를 확인한 뒤 클릭하고 필요 시 요소를 다시 조회 |
| 05-002 | 조건·순서별 클릭 | 부분 제공 | IWebElement.Click | 조건부·연속·다중 클릭은 기본 클릭을 조합해 처리 |
| 05-003 | 링크 검색·클릭 | 부분 제공 | By.LinkText | 완전 및 부분 일치 링크의 이동과 속성 조회 |
| 05-004 | 텍스트 교체 | 부분 제공 | IWebElement.Clear + SendKeys | 기존 값을 지우고 입력하며 끝의 줄바꿈은 제출 동작으로 구분 |
| 05-005 | 텍스트 추가·키 전송 | 부분 제공 | IWebElement.SendKeys | 기존 값을 보존하는 입력이 필요해 교체 동작과 분리 |
| 05-006 | 지우기·포커스·제출 | 부분 제공 | IWebElement.Clear / Submit | 개별 폼 제어는 기본 입력을 보완하며 포커스는 별도 처리 |
| 05-007 | 체크박스·라디오 | 부분 제공 | IWebElement.Selected | 현재 상태를 확인하고 필요할 때만 클릭해 중복 전환 방지 |
| 05-008 | 드롭다운 | 부분 제공 | Support.UI.SelectElement | 표준 select의 텍스트·값·인덱스 선택과 목록 조회 |
| 06-001 | 복합 마우스 조작 | 부분 제공 | Interactions.Actions | 호버·더블클릭·우클릭·드래그와 상대 좌표 동작 |
| 06-002 | 스크롤 | 부분 제공 | Interactions.Actions | 요소 노출 및 문서의 수직 이동을 명시적으로 제어 |
| 06-003 | 방향키·단축키 | 기본 제공 | Interactions.Actions | 키 조합과 방향키로 키보드 중심 UI 조작 |
| 06-004 | 데스크톱 좌표·입력 | 미제공 | — | 브라우저 밖의 입력은 OS와 표시 환경에 종속 |
| 07-001 | 제한 시간·실패 처리 | 부분 제공 | Support.UI.WebDriverWait | 대기 한도와 예외에 대상 및 조건을 남겨 무한 대기 방지 |
| 07-002 | 요소 자동 대기·재탐색 | 부분 제공 | Support.UI.WebDriverWait | 존재·가시성·클릭 가능·사라짐을 구별하고 일시적 DOM 교체에 대응 |
| 07-003 | 텍스트·속성·복합 대기 | 부분 제공 | Support.UI.WebDriverWait | 특정 값·링크 또는 여러 후보 중 하나가 나타날 때까지 대기 |
| 07-004 | 페이지 준비 대기 | 부분 제공 | ITimeouts.PageLoad | 탐색 직후 readyState와 로딩 제한 시간을 확인 |
| 07-005 | 프레임워크별 대기 | 미제공 | — | Angular 전용 안정화는 해당 사이트가 있을 때만 필요 |
| 07-006 | 고정 지연 | 미제공 | — | 대기 조건 없는 지연은 .NET 표준 시간 함수로 대체 |
| 08-001 | 페이지 정보·소스 | 부분 제공 | IWebDriver.Title / Url / PageSource | 탐색 결과의 제목·현재 주소·전체 HTML을 조회해 수집 결과 확인 |
| 08-002 | 요소 텍스트 | 부분 제공 | IWebElement.Text | 가시 텍스트와 DOM textContent를 구분해 결과 추출 |
| 08-003 | 속성·프로퍼티·값 | 부분 제공 | IWebElement.GetDomAttribute / GetDomProperty | 입력 후 바뀐 값과 원본 속성을 구분해 조회 |
| 08-004 | HTML 파싱·링크 수집 | 미제공 | — | 파서와 URL 중복 제거가 필요한 정적 콘텐츠 수집 |
| 09-001 | 스크립트 실행 | 기본 제공 | IJavaScriptExecutor.ExecuteScript | DOM 조회와 준비 상태 확인에 필요한 인수 전달·결과 반환 |
| 09-002 | 비동기 스크립트 | 기본 제공 | IJavaScriptExecutor.ExecuteAsyncScript | 콜백 완료와 비동기 시간 제한이 필요한 페이지 대상 |
| 09-003 | DOM 조작 | 부분 제공 | IJavaScriptExecutor | 속성·값·가시성·노드 변경은 웹앱 이벤트와 동기화 필요 |
| 09-004 | 스크립트 클릭·입력 | 부분 제공 | IJavaScriptExecutor | 기본 조작과 이벤트 순서가 달라 명시적 대체 동작으로 분리 |
| 09-005 | 외부 코드·스타일 삽입 | 미제공 | — | jQuery와 추가 스타일·메타 태그는 특정 페이지에만 사용 |
| 10-001 | 창·탭 전환 | 부분 제공 | ITargetLocator.Window / NewWindow | 새 창과 기존 핸들을 구분하고 원래 창으로 복귀 |
| 10-002 | 프레임 전환 | 부분 제공 | ITargetLocator.Frame | 중첩 프레임과 부모·기본 문서로의 복귀 처리 |
| 10-003 | 대화상자 처리 | 부분 제공 | ITargetLocator.Alert / IAlert | 브라우저 경고를 대기 후 수락하거나 취소해 다음 조작을 계속 |
| 10-004 | 프레임 내용 복제 | 미제공 | — | 문서 자체를 교체하는 특수 프레임 접근은 상태 복구 비용이 큼 |
| 11-001 | 쿠키 관리 | 부분 제공 | ICookieJar | 쿠키 CRUD와 파일 저장·복구 시 도메인과 만료 조건 확인 |
| 11-002 | 웹 저장소 | 부분 제공 | IJavaScriptExecutor | 출처별 로컬·세션 저장소를 구분해 조회 및 수정 |
| 11-003 | 세션 재사용 | 부분 제공 | IWebDriver | 테스트 간 세션 공유는 격리·정리 규칙이 필요 |
| 11-004 | 일회용 인증 코드 | 미제공 | — | 시간 기반 코드 생성과 입력은 별도 인증 요구가 있을 때 검토 |
| 12-001 | 파일 다운로드 | 부분 제공 | Chrome.ChromeOptions | 다운로드 경로와 파일 완료 여부·내용을 검증 |
| 12-002 | 파일 업로드 | 부분 제공 | IWebElement.SendKeys | 파일 입력 요소와 숨겨진 선택기 처리 |
| 12-003 | PDF 출력·내용 확인 | 부분 제공 | WebDriver.Print / PDF 파서 | 인쇄 지원과 PDF 텍스트 추출은 별도 의존성으로 검토 |
| 12-004 | 로컬 파일 입출력 | 미제공 | — | 일반 파일 및 폴더 작업은 System.IO로 대체 |
| 13-001 | 프록시 설정 | 부분 제공 | Proxy | 서버·PAC·예외 목록과 인증 환경의 호환성 검토 |
| 13-002 | 네트워크·콘솔 관찰 | 부분 제공 | Chromium.ChromiumDriver | 네트워크 이벤트와 콘솔 로그는 장애 분석에 사용 |
| 13-003 | 링크 상태 검사 | 미제공 | — | HTTP 상태 검사에는 별도 HTTP 클라이언트 필요 |
| 13-004 | 콘텐츠 필터링 | 미제공 | — | 광고 차단 목록과 차단 동작은 지속적 관리 필요 |
| 13-005 | 방문·참조 시뮬레이션 | 미제공 | — | 일반 자동화 시나리오에 포함되지 않는 부가 도구 |
| 14-001 | CDP 모드 시작·전환 | 확인 필요 | Chromium.ChromiumDriver | CDP 연결과 WebDriver 전환의 요구 여부 확인 필요 |
| 14-002 | CDP 명령·이벤트 | 부분 제공 | Chromium.ChromiumDriver.ExecuteCdpCommand | 프로토콜 버전과 이벤트 구독 방식에 따라 호환성 검토 |
| 14-003 | 독립 CDP 브라우저·탭 | 확인 필요 | — | WebDriver 없이 동작하는 동기·비동기 API는 별도 수요 확인 필요 |
| 15-001 | UC 실행·연결 관리 | 확인 필요 | — | 특수 실행 모드와 재연결은 브라우저 버전별 유지 비용 확인 필요 |
| 15-002 | 특수 페이지 상호작용 | 확인 필요 | — | 일반 시나리오에서 필요성이 확인되지 않은 별도 호환 영역 |
| 16-001 | 모바일 환경 에뮬레이션 | 부분 제공 | Chromium.ChromiumOptions | 뷰포트·픽셀 비율과 실제 기기 테스트의 범위를 구분 |
| 16-002 | 위치·시간대 설정 | 확인 필요 | Chromium.ChromiumDriver | 지역별 콘텐츠 시험에서 필요하며 독립 CDP 시작 인수로 제공 |
| 17-001 | 요소·텍스트 검증 | 부분 제공 | Support.UI.WebDriverWait | 검증 실패 표현과 메시지는 테스트 프레임워크 선택에 영향 |
| 17-002 | 페이지·값 검증 | 미제공 | — | 제목·URL·일반 값 비교는 .NET 테스트 도구로 대체 가능 |
| 17-003 | 지연 검증 | 미제공 | — | 여러 실패를 모아 종료 시 보고하는 테스트 전용 기능 |
| 17-004 | HTML 품질 검사 | 미제공 | — | 문서 구조 및 스크립트 유효성 진단은 별도 분석 도구 대상 |
| 18-001 | 스크린샷 | 부분 제공 | ITakesScreenshot | 장애 재현과 요소 캡처를 위해 파일 저장 규칙 추가 |
| 18-002 | 시각 회귀 검사 | 미제공 | — | 기준 이미지와 비교 허용 범위 관리가 필요 |
| 19-001 | 실패 증거·로그 | 부분 제공 | IWebDriver.PageSource | 실패 원인과 페이지 자료를 저장하며 민감정보 수집을 제한 |
| 19-002 | 대시보드·보고서 | 미제공 | — | 실행 결과 집계와 대시보드는 테스트 실행기 도입 후 평가 |
| 20-001 | 테스트 생명주기·픽스처 | 미제공 | — | pytest·nose·unittest 훅을 .NET 테스트 실행기에서 제공할지 검토 |
| 20-002 | BDD 및 Gherkin | 미제공 | — | 시나리오 문장과 단계 정의는 BDD 도입 시에만 유지 |
| 20-003 | 수동 검증·MasterQA | 미제공 | — | 사람의 확인이 필요한 테스트 전용 흐름 |
| 20-004 | 테스트 디버그·실행 제어 | 미제공 | — | 중단·추적·실패 처리 방식은 실행기에 종속 |
| 20-005 | 호출 빈도·실행 시간 데코레이터 | 미제공 | — | Python 데코레이터가 제공하는 지연과 호출 제한은 요청량 관리에 유용 |
| 21-001 | 복수 드라이버·병렬 실행 | 부분 제공 | IWebDriver | 세션 전환과 병렬 자원 격리 필요 |
| 21-002 | Grid·원격 실행 | 부분 제공 | Remote.RemoteWebDriver | 원격 주소와 capabilities 전달은 분산 실행 수요에 따라 추가 |
| 22-001 | 녹화·코드 생성 | 미제공 | — | 녹화 이벤트에서 C# 코드를 생성할지 제품 방향 확인 필요 |
| 22-002 | GUI 실행기 | 미제공 | — | Commander와 Behave GUI는 별도 데스크톱 제품 영역 |
| 22-003 | 프로젝트·객체 생성 | 미제공 | — | 테스트 틀과 페이지 객체 코드 생성은 개발 편의 기능 |
| 22-004 | CasePlans | 미제공 | — | 마크다운 기반 테스트 케이스 관리는 실행과 분리 |
| 23-001 | 프레젠테이션 | 미제공 | — | 슬라이드 작성 및 발표는 자동화 라이브러리의 기본 흐름 밖 |
| 23-002 | 차트 | 미제공 | — | 차트 데이터와 시각화는 분석 도구 영역 |
| 23-003 | 사이트 투어 | 미제공 | — | 화면 안내 단계를 제작하고 재생하는 보조 기능 |
| 23-004 | 입력 대화상자 | 미제공 | — | 사용자에게 직접 입력을 받는 대화형 실행 전용 |
| 23-005 | 데모·강조·메시지 | 미제공 | — | 화면 강조와 설명 메시지는 시연 또는 디버깅에 유용 |
| 24-001 | MCP 도구 | 미제공 | — | 에이전트용 도구 서버가 제품에 필요한지 확인 필요 |
| 24-002 | Playwright 연동 | 미제공 | — | 복수 엔진 지원 여부에 따라 별도 런타임 필요 |
| 24-003 | DB·S3 결과 저장 | 미제공 | — | 외부 저장소 연결과 인증 정보 관리 필요 |
| 24-004 | CI·컨테이너 연동 | 미제공 | — | 빌드 및 실행 환경 예제는 배포 대상 선정 후 적용 |
| 25-001 | 다국어 API | 미제공 | — | 번역 메서드는 원본과 동작이 겹치고 언어별 관리 비용이 큼 |
| 25-002 | CLI·도움말 | 미제공 | — | 명령 별칭과 도움말은 CLI 배포 여부에 따라 결정 |
| 25-003 | 설정·사용자 변수 | 미제공 | — | 환경 설정 파일과 사용자 변수 전달을 .NET 구성 방식과 대조 |
| 25-004 | 문자열 난독화 | 미제공 | — | 기존 문자열 호환에만 쓰이며 비밀정보 관리는 별도 처리 |
| 25-005 | 내부 지원·호환 도구 | 미제공 | — | 리소스·플랫폼·서식·호환 보조 코드는 상위 동작 단위로 재검토 |

## 확인한 공식 .NET 레퍼런스

[IWebDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IWebDriver.html) · [IWebElement](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IWebElement.html) · [ISearchContext](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ISearchContext.html) · [By](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.By.html) · [INavigation](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.INavigation.html) · [ITargetLocator](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ITargetLocator.html) · [IAlert](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IAlert.html) · [IJavaScriptExecutor](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IJavaScriptExecutor.html) · [Interactions.Actions](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Interactions.Actions.html) · [ICookieJar](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ICookieJar.html) · [ITakesScreenshot](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ITakesScreenshot.html) · [IWindow](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.IWindow.html) · [Chrome.ChromeDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Chrome.ChromeDriver.html) · [Chrome.ChromeOptions](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Chrome.ChromeOptions.html) · [Chromium.ChromiumOptions](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Chromium.ChromiumOptions.html) · [Chromium.ChromiumDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Chromium.ChromiumDriver.html) · [Remote.RemoteWebDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Remote.RemoteWebDriver.html) · [Support.UI.SelectElement](https://www.selenium.dev/selenium/docs/api/dotnet/support/OpenQA.Selenium.Support.UI.SelectElement.html) · [Support.UI.WebDriverWait](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Support.UI.WebDriverWait.html) · [ITimeouts](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.ITimeouts.html) · [WebDriver](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.WebDriver.html) · [DriverOptions](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.DriverOptions.html) · [Proxy](https://www.selenium.dev/selenium/docs/api/dotnet/webdriver/OpenQA.Selenium.Proxy.html)

Python의 기본 Selenium 사용 예와 래퍼 사용 예는 [마이그레이션 예제](../../examples/migration/raw_selenium/ReadMe.md)에서 비교할 수 있습니다.
