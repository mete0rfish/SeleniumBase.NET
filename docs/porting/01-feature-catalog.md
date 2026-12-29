# SeleniumBase 전체 기능 목록

Python SeleniumBase 4.60.4 · Selenium 4.55.0 · 기준 코드 `2bfd82a3`. 25개 분야의 **103개 기능군**을 Google Chrome 전용 C# DLL 관점에서 평가했습니다. 웹 자동화와 크롤링을 주목적으로 하며 CDP 및 UC Mode를 우선합니다. 한 기능군 안의 개별 동작과 여러 호출 방식은 [상세 대조표](02-api-inventory.csv)에 남겼습니다.

[.NET 비교](03-dotnet-comparison.md) · [평가표](04-feature-evaluation.csv) · [선택 입력](05-core-checklist.md) · [첫 버전 권장안](06-mvp-scope.md)

## 조사 범위와 중복 처리

패키지·진입점 Python 파일 128개와 예제 450개를 분석했습니다. 상세 대조표 6,232행은 옵션 별칭과 BDD 문장까지 포함한 노출·구현 위치 수입니다. BaseCase, DriverMethods, CDPMethods의 직접 정의 메서드 752개는 같은 클래스의 위임과 별칭을 합치면 대표 메서드 655개입니다. 이후 실행 방식이 달라도 같은 사용자 목적에 기여하면 같은 기능군에 배치했습니다.

예를 들어 goto와 visit은 open으로, type과 fill은 update_text로 이어집니다. send_keys는 기존 값을 보존합니다. BaseCase.get은 URL과 선택자 분기를 모두 기록하며 CDP의 get은 URL 이동으로 처리합니다. 동일 그룹의 모든 인수와 반환값이 같다는 의미는 없습니다.

| 대조표 행 유형 | 건수 |
| --- | --- |
| BDD 문장 | 669 |
| Behave 옵션 | 224 |
| CLI | 46 |
| MCP 도구 | 24 |
| 내부 동작 | 31 |
| 동적 연결 | 454 |
| 드라이버 접근 | 2 |
| 메서드 | 2546 |
| 문서화된 내부 API | 2 |
| 생성자 | 40 |
| 설정 | 52 |
| 스크립트 옵션 참조 | 202 |
| 실행 옵션 | 510 |
| 실행 인수 | 329 |
| 연동 예제 | 81 |
| 재노출 | 31 |
| 진입점 | 11 |
| 클래스 | 143 |
| 키워드 인수 | 67 |
| 하위 명령 옵션 참조 | 164 |
| 함수 | 604 |

세부 표의 ID가 두 개면 두 기능에서 모두 참조합니다. 연결 대상은 직접 위임·문서상 별칭·동적 할당 또는 옵션 대표 표기입니다. 대표 메서드는 세 주요 클래스 기준입니다. 경로 끝 숫자는 정의 또는 등록문의 시작 줄입니다. 설정값과 키는 복사하지 않습니다.

### 해석 한계

Git에서 추적하는 Python 정의와 정적으로 확인되는 연결을 조사했습니다. 일반 내부 함수는 모듈 용도에 따라 묶고 Shadow DOM 등 숨은 동작을 별도로 추적했습니다. 외부 라이브러리에서 그대로 상속한 API는 기본 WebDriver 접근으로 묶었습니다. 동적 문자열, 외부 플러그인, 실행 시점의 옵션 조합에는 누락 가능성이 있습니다. 스크립트·하위 명령 옵션 참조에는 다른 실행기에 전달하는 문자열도 포함됩니다.

예제 열은 동명 호출·키워드 인수·옵션 문자열이 있는 파일 수와 경로입니다. 실제 객체 타입이나 업무 사용 빈도를 추론하지 않습니다. CDP와 UC Mode가 P0여도 두 모드의 모든 메서드가 포함되는 것은 아닙니다. 예를 들어 15-001의 세션 관리와 15-002의 특수 동작을 구분합니다.

## 문서와 코드 대조

**BaseCase** · [method_summary.md](../../help_docs/method_summary.md)에서 호출명 458개 중 458개 연결. 구현 연결 미확인 항목은 없음.

문서의 self 호출 패턴 밖에 있는 코드 이름 18개 `create_driverjs_tour`, `has_exception`, `is_connected`, `jq_format`, `main`, `run`, `save_teardown_screenshot`, `setUp`, `setUpClass`, `tearDown`, `tearDownClass`, `uc_gui_click_cf`, `uc_gui_click_rc`, `uc_gui_handle_cf`, `uc_gui_handle_rc`, `uc_open_with_cdp_mode`, `uc_switch_to_frame`, `visit_url`

**CDP** · [cdp_mode_methods.md](../../help_docs/cdp_mode_methods.md)에서 호출명 216개 중 216개 연결. 구현 연결 미확인 항목은 없음.

문서의 sb 호출 패턴 밖에 있는 코드 이름 4개 `activate_cdp_mode`, `get_page_title`, `scroll_by_y`, `stop`

**CDP 요소** · [cdp_mode_methods.md](../../help_docs/cdp_mode_methods.md)에서 호출명 31개 중 31개 연결. 구현 연결 미확인 항목은 없음.

[실행 옵션 문서](../../help_docs/customizing_test_runs.md)의 긴 옵션 127개 중 113개가 pytest 플러그인과 일치합니다. 등록 목록 밖의 표기 `--co`, `--collect-only`, `--dist`, `--html`, `--junit-xml`, `--pdb`, `--report`, `--reruns`, `--reruns-delay`, `--show_report`, `--test-type`, `--trace`, `--use-angle`, `--use-gl`에는 pytest 자체·다른 플러그인·브라우저 플래그도 포함됩니다. 반대 방향으로는 155개 표기가 문서에 그대로 나오지 않습니다. 별칭을 포함한 모든 등록 표기는 대조표에서 확인할 수 있습니다.

함수명 비교는 문서의 호출 형태에 한정됩니다. 주석의 별칭·생명주기 메서드·속성과 비동기 메서드는 차이를 만들 수 있습니다. CDP 요소는 문서에서 코드 방향으로 검사합니다.

## 분야별 기능

권장 등급은 P0 26개 · P1 22개 · P2 16개 · P3 39개 · 보류 0개입니다. 표의 API·옵션은 예시이며 실제 채택 범위는 첫 버전 문서에서 정합니다.

### 01 브라우저 관리

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 01-001 | 브라우저 시작·종료 | P0 | 호출 프로젝트가 Chrome 세션을 만들고 예외·취소 시에도 자신이 연 자원만 정리 | `Driver`, `SB` |
| 01-002 | 드라이버 설치·버전 확인 | P1 | Chrome 버전 호환 실패는 즉시 알려주되 별도 설치·업데이트 관리 화면은 생략 | `BaseCase.get_chrome_version`, `BaseCase.get_chromium_version` |
| 01-003 | 브라우저 종류 선택 | P3 | 지원 브라우저를 Google Chrome으로 고정해 타 브라우저 선택과 호환 계층 제외 | `BaseCase.is_chromium`, `get_valid_binary_names_for_browser` |
| 01-004 | 연결 상태 확인 | P0 | UC 연결과 CDP 채널의 상태를 별개로 확인해 잘못된 대상에 명령을 보내지 않도록 처리 | `BaseCase.is_connected`, `BaseCase.is_online` |
| 01-005 | 기본 WebDriver 접근 | P2 | 기본 동작은 공통 API로 처리하고 WebDriver 전용 접근은 독립 CDP에 제공할 수 없어 후순위 | `BaseCase.driver` |

### 02 브라우저 설정

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 02-001 | 기본 실행 옵션 | P0 | Chrome 실행 경로와 화면 표시 여부를 호출 프로젝트가 지정 | `Driver.headless`, `SB.headless` |
| 02-002 | 창 크기·위치 | P2 | 반응형 화면에서 크기 재현이 필요할 때 추가 | `BaseCase.get_screen_rect`, `BaseCase.get_window_rect` |
| 02-003 | 프로필·확장 프로그램 | P1 | 반복 방문에 유용한 프로필 경로를 우선하고 확장 프로그램 설치 자동화는 후순위 | `BaseCase.install_addon`, `add_chrome_ext_dir` |
| 02-004 | 브라우저별 고급 옵션 | P2 | Chrome 전용 고급 환경설정은 실제 사이트 요구가 있을 때 추가 | `BaseCase.disable_beforeunload`, `CDPMethods.grant_permissions` |
| 02-005 | 언어·사용자 에이전트 | P2 | 다국어 페이지에서 지역별 결과가 필요한 경우에 적용 | `BaseCase.get_locale_code`, `BaseCase.get_user_agent` |
| 02-006 | 시작 속도·렌더링 조정 | P2 | 리소스 로딩 최적화는 수집 결과 누락 위험을 검증한 후 도입 | `get_driver.disable_gpu`, `get_driver.disable_js` |

### 03 페이지 탐색

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 03-001 | URL 이동 | P0 | 목록·상세·다음 페이지로 이동하고 호출자에게 최종 주소를 제공 | `BaseCase.goto`, `BaseCase.open` |
| 03-002 | 이력 이동·새로고침 | P1 | 목록 복귀나 수동 갱신이 필요한 페이지에서 유용 | `BaseCase.refresh`, `BaseCase.refresh_page` |
| 03-003 | HTML 직접 로딩 | P2 | 로컬 테스트에는 유용하나 일반 수집은 URL 탐색으로 시작 | `BaseCase.load_html_string`, `BaseCase.set_content` |

### 04 요소 검색

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 04-001 | 단일 요소 검색 | P0 | 두 실행 경로에서 CSS와 XPath로 같은 요소를 조회 | `BaseCase.find_element`, `BaseCase.get_element` |
| 04-002 | 여러 요소 검색 | P0 | 반복되는 목록·표의 모든 행을 문서 순서로 수집하고 빈 목록을 구분 | `BaseCase.find_elements`, `BaseCase.find_visible_elements` |
| 04-003 | 확장 선택자·변환 | P1 | 텍스트 포함 문법과 선택자 변환은 편의 기능으로 추가 검토 | `BaseCase.convert_css_to_xpath`, `BaseCase.convert_xpath_to_css` |
| 04-004 | Shadow DOM 탐색 | P1 | 웹 컴포넌트 사용 페이지의 탐색을 보완 | `BaseCase.__get_shadow_element`, `cdp_util.start.expert` |
| 04-005 | 요소 상태 확인 | P0 | 가시성·활성화 상태로 다음 페이지 이동과 추가 로딩 가능 여부를 판단 | `BaseCase.is_element_present`, `BaseCase.is_element_visible` |

### 05 요소 조작

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 05-001 | 기본 클릭 | P0 | 더 보기·검색·페이지 이동 버튼을 한 번씩 조작하고 결과 변화는 조건으로 대기 | `BaseCase.click`, `BaseCase.click_active_element` |
| 05-002 | 조건·순서별 클릭 | P1 | 반복 클릭과 조건부 클릭은 기본 클릭 및 상태 조회의 조합으로도 가능 | `BaseCase.click_chain`, `BaseCase.slow_click` |
| 05-003 | 링크 검색·클릭 | P1 | 링크 텍스트 기반 클릭은 URL 추출과 CSS 검색으로 대체 가능 | `BaseCase.get_link_attribute`, `BaseCase.get_link_text_attribute` |
| 05-004 | 텍스트 교체 | P0 | 검색어와 필터 값을 교체해 수집 대상 지정 | `BaseCase.fill`, `BaseCase.type` |
| 05-005 | 텍스트 추가·키 전송 | P1 | 기본 검색은 값 교체와 제출로 처리하고 글자 추가·개별 키 전송은 이후 지원 | `BaseCase.add_text`, `BaseCase.send_keys` |
| 05-006 | 지우기·포커스·제출 | P1 | 명시적인 포커스와 개별 제출은 기본 폼 조작을 보완 | `BaseCase.clear`, `BaseCase.submit` |
| 05-007 | 체크박스·라디오 | P1 | 필터가 체크박스인 페이지의 중복 클릭 방지 | `BaseCase.check_if_unchecked`, `BaseCase.select_if_unselected` |
| 05-008 | 드롭다운 | P1 | 표준 select 기반 필터에 필요한 별도 편의 API | `BaseCase.select_option_by_index`, `BaseCase.select_option_by_text` |

### 06 마우스·키보드

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 06-001 | 복합 마우스 조작 | P1 | 호버·드래그로 메뉴를 여는 페이지의 추가 동작 | `BaseCase.context_click`, `BaseCase.double_click` |
| 06-002 | 스크롤 | P0 | 지연 로딩 목록을 스크롤하여 다음 항목을 노출 | `BaseCase.scroll_to`, `BaseCase.scroll_to_element` |
| 06-003 | 방향키·단축키 | P2 | 방향키와 조합키 기반 UI를 사용할 때 추가 | `BaseCase.press_down_arrow`, `BaseCase.press_up_arrow` |
| 06-004 | 데스크톱 좌표·입력 | P3 | OS 입력은 헤드리스 DLL의 공통 동작에서 제외 | `BaseCase.get_element_at_x_y`, `BaseCase.get_gui_element_rect` |

### 07 대기 및 안정성

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 07-001 | 제한 시간·실패 처리 | P0 | 비동기 호출의 취소·제한 시간과 실패한 작업을 호출자가 구분 | `BaseCase.set_default_timeout`, `SMALL_TIMEOUT` |
| 07-002 | 요소 자동 대기·재탐색 | P0 | 페이지 재렌더링 시 갱신된 요소를 찾고 클릭·입력 중복 실행 방지 | `BaseCase.wait_for_element_clickable`, `BaseCase.wait_for_element_visible` |
| 07-003 | 텍스트·속성·복합 대기 | P0 | 문구·속성·목록 개수의 변화로 AJAX 갱신 완료와 빈 결과를 판별 | `BaseCase.wait_for_any_of_elements_visible`, `BaseCase.wait_for_attribute` |
| 07-004 | 페이지 준비 대기 | P0 | 탐색 종료와 동적 콘텐츠 준비를 구분해 빈 목록의 조기 반환을 예방 | `BaseCase.wait_for_ready_state_complete`, `get_driver.page_load_strategy` |
| 07-005 | 프레임워크별 대기 | P3 | 프레임워크 전용 대기 대신 공통 조건 대기를 사용 | `BaseCase.wait_for_angularjs`, `wait_for_angularjs` |
| 07-006 | 고정 지연 | P3 | 정해진 지연은 호출 측의 .NET 시간 함수로 처리 | `BaseCase.sleep`, `BaseCase.wait` |

### 08 데이터 추출

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 08-001 | 페이지 정보·소스 | P0 | 결과의 출처와 재처리를 위해 현재 URL·제목·렌더링된 HTML 반환 | `BaseCase.get_current_url`, `BaseCase.get_origin` |
| 08-002 | 요소 텍스트 | P0 | 표·목록에서 보이는 텍스트와 전체 노드 내용을 구분해 수집 | `BaseCase.get_text`, `BaseCase.get_text_content` |
| 08-003 | 속성·프로퍼티·값 | P0 | href·src·data 속성과 폼의 현재 프로퍼티를 구분해 수집 | `BaseCase.get_attribute`, `BaseCase.get_property` |
| 08-004 | HTML 파싱·링크 수집 | P0 | 페이지의 링크를 절대 URL로 변환하고 중복을 제거해 호출 프로젝트에 반환 | `BaseCase.get_beautiful_soup`, `BaseCase.get_unique_links` |

### 09 JavaScript

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 09-001 | 스크립트 실행 | P0 | 동적 콘텐츠를 조회하는 스크립트의 인수와 반환값을 공통 API로 전달 | `BaseCase.evaluate`, `BaseCase.execute_script` |
| 09-002 | 비동기 스크립트 | P1 | 페이지 내부 콜백 완료 대기 기능이며 DLL 메서드의 비동기 호출과 별개 | `BaseCase.execute_async_script`, `execute_async_script` |
| 09-003 | DOM 조작 | P2 | 수집 원문 변경을 피하기 위해 직접 DOM 수정 도구는 선택 기능으로 유지 | `BaseCase.set_attribute`, `BaseCase.set_attributes` |
| 09-004 | 스크립트 클릭·입력 | P1 | 일반 클릭과 이벤트 순서가 달라 명시적 요청이 있을 때만 도입 | `BaseCase.js_click`, `BaseCase.js_click_if_present` |
| 09-005 | 외부 코드·스타일 삽입 | P3 | 외부 스크립트와 스타일 주입은 일반 수집에 불필요 | `BaseCase.activate_jquery`, `BaseCase.jquery_click` |

### 10 창 및 프레임

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 10-001 | 창·탭 전환 | P0 | 목록 탭을 유지하며 상세 탭의 결과를 수집한 뒤 원래 탭으로 복귀 | `BaseCase.open_new_window`, `BaseCase.switch_to_window` |
| 10-002 | 프레임 전환 | P1 | 수집 대상이 프레임 안에 있는 사이트에서 추가 | `BaseCase.is_element_in_an_iframe`, `BaseCase.switch_to_frame_of_element` |
| 10-003 | 대화상자 처리 | P1 | 예상치 못한 대화상자는 오류로 알리고 직접 수락·취소 기능은 후속 지원 | `BaseCase.is_alert_present`, `BaseCase.wait_for_and_accept_alert` |
| 10-004 | 프레임 내용 복제 | P3 | 프레임 내용 복제는 원본 상태와 다를 수 있어 제외 | `BaseCase.set_content_to_default`, `BaseCase.set_content_to_frame` |

### 11 세션 관리

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 11-001 | 쿠키 관리 | P0 | 동일 세션에서 페이지를 오갈 때 도메인별 쿠키 상태를 유지하고 제어 | `BaseCase.load_cookies`, `BaseCase.save_cookies` |
| 11-002 | 웹 저장소 | P1 | 저장소를 직접 조회해야 하는 사이트를 위한 보완 기능 | `BaseCase.get_local_storage_item`, `BaseCase.set_local_storage_item` |
| 11-003 | 세션 재사용 | P1 | 한 세션에서 반복 탐색은 기본 지원하고 별도 작업 간 세션 재사용은 후속 검토 | `--rs`, `end_reused_class_session_as_needed` |
| 11-004 | 일회용 인증 코드 | P3 | 인증 흐름은 호출 프로젝트의 계정 정책에 맡김 | `BaseCase.enter_mfa_code`, `BaseCase.get_mfa_code` |

### 12 파일 처리

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 12-001 | 파일 다운로드 | P1 | 파일 자체가 수집 대상일 때 경로 지정과 완료 확인을 추가 | `BaseCase.download_file`, `BaseCase.get_downloads_folder` |
| 12-002 | 파일 업로드 | P2 | 업로드가 필요한 폼 자동화에 한정 | `BaseCase.choose_file`, `BaseCase.show_file_choosers` |
| 12-003 | PDF 출력·내용 확인 | P2 | PDF 텍스트 분석은 별도 파서의 영역 | `BaseCase.save_as_pdf`, `BaseCase.save_as_pdf_to_logs` |
| 12-004 | 로컬 파일 입출력 | P3 | 일반 파일 입출력은 호출 프로젝트의 System.IO 사용 | `BaseCase.create_folder`, `BaseCase.save_file_as` |

### 13 네트워크

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 13-001 | 프록시 설정 | P2 | 조직의 네트워크 구성이 필요할 때 Chrome 프록시 설정 검토 | `sbase --proxy`, `sbase proxy` |
| 13-002 | 네트워크·콘솔 관찰 | P0 | 요청과 응답의 URL·상태·완료 이벤트를 연결해 동적 목록의 로딩과 오류를 관찰 | `BaseCase.console_log_string`, `BaseCase.start_recording_console_logs` |
| 13-003 | 링크 상태 검사 | P2 | 별도 HTTP 상태 검사는 수집기 정책에 따라 수행 | `BaseCase.assert_link_status_code_is_not_404`, `BaseCase.get_link_status_code` |
| 13-004 | 콘텐츠 필터링 | P3 | 콘텐츠 필터 변경은 페이지 결과를 바꿀 수 있어 제외 | `BaseCase.ad_block`, `BaseCase.block_ads` |
| 13-005 | 방문·참조 시뮬레이션 | P3 | 일반 자동화 시나리오에 포함되지 않는 부가 도구 | `BaseCase.generate_referral`, `BaseCase.generate_traffic` |

### 14 CDP Mode

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 14-001 | CDP 모드 시작·전환 | P0 | 같은 Chrome 탭과 페이지 상태를 유지하며 UC 세션에서 CDP 제어로 전환 | `BaseCase.activate_cdp_mode`, `DriverMethods.is_cdp_mode_active` |
| 14-002 | CDP 명령·이벤트 | P0 | 명령 응답과 비동기 이벤트를 분리해 두 실행 경로에서 재사용 | `BaseCase.execute_cdp_cmd`, `CDPMethods.get_event_loop` |
| 14-003 | 독립 CDP 브라우저·탭 | P0 | ChromeDriver 없이 Chrome에 연결해 탐색과 수집을 수행하는 독립 경로 | `Chrome`, `sb_cdp` |

### 15 UC Mode

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 15-001 | UC 실행·연결 관리 | P0 | UC 세션 실행·연결 해제·재연결 및 종료의 호환성부터 검증 | `--uc`, `BaseCase.uc_open` |
| 15-002 | 특수 페이지 상호작용 | P3 | 특정 사이트의 특수 상호작용은 UC 세션 관리와 분리해 제외 | `CDPMethods.click_captcha`, `CDPMethods.solve_captcha` |

### 16 모바일 환경

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 16-001 | 모바일 환경 에뮬레이션 | P2 | 모바일 화면 수집이 필요할 때 Chrome 에뮬레이션 검토 | `get_driver.device_width`, `get_driver.mobile_emulator` |
| 16-002 | 위치·시간대 설정 | P2 | 지역·시간대별 테스트는 선택 기능 | `cdp_util.start.geoloc`, `cdp_util.start.tzone` |

### 17 테스트 검증

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 17-001 | 요소·텍스트 검증 | P3 | 결과 검증은 DLL을 호출하는 프로젝트의 테스트 도구에서 수행 | `BaseCase.assert_any_of_elements_visible`, `BaseCase.assert_attribute` |
| 17-002 | 페이지·값 검증 | P3 | 일반 값과 페이지 검증은 호출자 책임 | `BaseCase.assert_false`, `BaseCase.assert_true` |
| 17-003 | 지연 검증 | P3 | 지연 검증 보고는 테스트 프레임워크 영역 | `BaseCase.deferred_assert_element`, `BaseCase.deferred_assert_element_present` |
| 17-004 | HTML 품질 검사 | P3 | HTML 품질 검사는 데이터 조회와 분리 | `BaseCase.inspect_html`, `is_html_inspector_activated` |

### 18 시각적 검증

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 18-001 | 스크린샷 | P1 | 수집 실패를 진단하기 위한 선택적 화면 캡처 | `BaseCase.save_screenshot`, `BaseCase.save_screenshot_to_logs` |
| 18-002 | 시각 회귀 검사 | P3 | 시각적 회귀 테스트 도구는 제외 | `BaseCase.check_window`, `get_visual_baseline_folder` |

### 19 로그 및 보고서

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 19-001 | 실패 증거·로그 | P1 | 상세 실패 로그는 선택적 콜백으로 제공하고 파일 저장은 호출자에게 위임 | `BaseCase.save_data_to_logs`, `BaseCase.save_page_source_to_logs` |
| 19-002 | 대시보드·보고서 | P3 | 테스트 결과 대시보드와 보고서는 DLL에서 제외 | `--dashboard`, `HTML_REPORT` |

### 20 테스트 프레임워크

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 20-001 | 테스트 생명주기·픽스처 | P3 | pytest·nose·unittest와 같은 테스트 실행기 및 픽스처는 DLL에 포함하지 않음 | `BaseCase.main`, `BaseCase.skip` |
| 20-002 | BDD 및 Gherkin | P3 | BDD 문법으로 테스트를 실행하는 기능은 제외 | `normalize_text`, `open_url` |
| 20-003 | 수동 검증·MasterQA | P3 | 사람의 확인이 필요한 테스트 전용 흐름 제외 | `--verify-delay`, `MasterQA.verify` |
| 20-004 | 테스트 디버그·실행 제어 | P3 | 테스트 실행기의 디버깅 옵션은 제외 | `--final-debug`, `--final-trace` |
| 20-005 | 호출 빈도·실행 시간 데코레이터 | P2 | 호출 빈도와 작업 일정은 소비 프로젝트가 조절 | `print_runtime`, `rate_limited` |

### 21 병렬 및 원격 실행

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 21-001 | 복수 드라이버·병렬 실행 | P1 | 복수 세션 동시 작업은 단일 세션의 안정성 확인 후 도입 | `BaseCase.get_new_driver`, `BaseCase.switch_to_driver` |
| 21-002 | Grid·원격 실행 | P3 | 우선 로컬 Chrome을 지원하므로 분산 실행용 Grid는 제외 | `get_driver.protocol`, `get_driver.use_grid` |

### 22 자동화 개발 도구

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 22-001 | 녹화·코드 생성 | P3 | 녹화와 코드 생성 도구는 DLL 배포 대상에서 제외 | `BaseCase.activate_recorder`, `BaseCase.save_recorded_actions` |
| 22-002 | GUI 실행기 | P3 | Commander와 Behave GUI는 별도 데스크톱 제품 영역 | `sbase commander`, `sbase gui` |
| 22-003 | 프로젝트·객체 생성 | P3 | 테스트 틀과 페이지 객체 코드 생성은 개발 편의 기능 | `sbase mkdir`, `sbase mkfile` |
| 22-004 | CasePlans | P3 | 마크다운 기반 테스트 케이스 관리는 실행과 분리 | `sbase case-plans`, `sbase caseplans` |

### 23 부가 기능

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 23-001 | 프레젠테이션 | P3 | 슬라이드 작성 및 발표는 자동화 라이브러리의 기본 흐름 밖 | `BaseCase.add_slide`, `BaseCase.create_presentation` |
| 23-002 | 차트 | P3 | 차트 데이터와 시각화는 분석 도구 영역 | `BaseCase.create_bar_chart`, `BaseCase.create_pie_chart` |
| 23-003 | 사이트 투어 | P3 | 화면 안내 단계를 제작하고 재생하는 보조 기능 | `BaseCase.create_shepherd_tour`, `BaseCase.create_tour` |
| 23-004 | 입력 대화상자 | P3 | 사용자에게 직접 입력을 받는 대화형 실행 전용 | `BaseCase.activate_jquery_confirm`, `BaseCase.set_jqc_theme` |
| 23-005 | 데모·강조·메시지 | P3 | 데모와 화면 강조는 크롤링 결과에 필요하지 않음 | `BaseCase.activate_demo_mode`, `BaseCase.deactivate_demo_mode` |

### 24 외부 연동

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 24-001 | MCP 도구 | P3 | 외부 에이전트용 MCP 서버는 참조 DLL의 범위 밖 | `mcp.close_browser`, `mcp.start_browser` |
| 24-002 | Playwright 연동 | P3 | 별도 Playwright 런타임과의 연동은 제외 | `raw_basic_async.py`, `raw_basic_sync.py` |
| 24-003 | DB·S3 결과 저장 | P3 | 수집 데이터 저장과 인증은 호출 프로젝트의 책임 | `--with-db-reporting`, `--with-s3-logging` |
| 24-004 | CI·컨테이너 연동 | P3 | 배포 파이프라인 예제는 제품 기능에서 제외 | `Dockerfile`, `Linuxfile.sh` |

### 25 기타 및 호환성

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 25-001 | 다국어 API | P3 | 번역 메서드는 원본과 동작이 겹치고 언어별 관리 비용이 큼 | `invalid_run_command`, `sbase translate` |
| 25-002 | CLI·도움말 | P3 | 호출 프로젝트가 DLL을 직접 참조하므로 별도 CLI와 도움말 제외 | `sbase help`, `sbase options` |
| 25-003 | 설정·사용자 변수 | P2 | 필수 Chrome 옵션은 공개 API에서 전달하고 파일 기반 환경설정은 선택 기능 | `--env`, `set_settings` |
| 25-004 | 문자열 난독화 | P3 | 기존 문자열 호환에만 쓰이며 비밀정보 관리는 별도 처리 | `is_obfuscated`, `str_xor` |
| 25-005 | 내부 지원·호환 도구 | P3 | 리소스·플랫폼·서식·호환 보조 코드는 상위 동작 단위로 재검토 | `deprecated`, `get_dash_pie_png1` |
