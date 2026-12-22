# SeleniumBase 전체 기능 목록

Python SeleniumBase 4.60.4 · Selenium 4.55.0 · 기준 코드 `2bfd82a3`. 25개 분야의 **103개 기능군**을 검토 단위로 삼았습니다. 한 기능군 안의 개별 동작과 여러 호출 방식은 [상세 대조표](02-api-inventory.csv)에 남겼습니다.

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

예제 열은 동명 호출·키워드 인수·옵션 문자열이 있는 파일 수와 경로입니다. 실제 객체 타입이나 업무 사용 빈도를 추론하지 않습니다. CDP·UC·번역 API에서 공통 동작을 발견해도 해당 모드 전체의 채택 여부는 별도로 결정합니다.

## 문서와 코드 대조

**BaseCase** · [method_summary.md](../../help_docs/method_summary.md)에서 호출명 458개 중 458개 연결. 구현 연결 미확인 항목은 없음.

문서의 self 호출 패턴 밖에 있는 코드 이름 18개 `create_driverjs_tour`, `has_exception`, `is_connected`, `jq_format`, `main`, `run`, `save_teardown_screenshot`, `setUp`, `setUpClass`, `tearDown`, `tearDownClass`, `uc_gui_click_cf`, `uc_gui_click_rc`, `uc_gui_handle_cf`, `uc_gui_handle_rc`, `uc_open_with_cdp_mode`, `uc_switch_to_frame`, `visit_url`

**CDP** · [cdp_mode_methods.md](../../help_docs/cdp_mode_methods.md)에서 호출명 216개 중 216개 연결. 구현 연결 미확인 항목은 없음.

문서의 sb 호출 패턴 밖에 있는 코드 이름 4개 `activate_cdp_mode`, `get_page_title`, `scroll_by_y`, `stop`

**CDP 요소** · [cdp_mode_methods.md](../../help_docs/cdp_mode_methods.md)에서 호출명 31개 중 31개 연결. 구현 연결 미확인 항목은 없음.

[실행 옵션 문서](../../help_docs/customizing_test_runs.md)의 긴 옵션 127개 중 113개가 pytest 플러그인과 일치합니다. 등록 목록 밖의 표기 `--co`, `--collect-only`, `--dist`, `--html`, `--junit-xml`, `--pdb`, `--report`, `--reruns`, `--reruns-delay`, `--show_report`, `--test-type`, `--trace`, `--use-angle`, `--use-gl`에는 pytest 자체·다른 플러그인·브라우저 플래그도 포함됩니다. 반대 방향으로는 155개 표기가 문서에 그대로 나오지 않습니다. 별칭을 포함한 모든 등록 표기는 대조표에서 확인할 수 있습니다.

함수명 비교는 문서의 호출 형태에 한정됩니다. 주석의 별칭·생명주기 메서드·속성과 비동기 메서드는 차이를 만들 수 있습니다. CDP 요소는 문서에서 코드 방향으로 검사합니다.

## 분야별 기능

권장 등급은 P0 19개 · P1 23개 · P2 39개 · P3 13개 · 보류 9개입니다. 표의 API·옵션은 예시이며 실제 채택 범위는 첫 버전 문서에서 정합니다.

### 01 브라우저 관리

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 01-001 | 브라우저 시작·종료 | P0 | 세션을 생성하고 오류가 나도 Quit으로 정리하는 모든 흐름의 출발점 | `Driver`, `SB` |
| 01-002 | 드라이버 설치·버전 확인 | P1 | 기본 자동 관리에 맡기고 별도 설치 명령과 버전 지정은 호환 문제가 생길 때 검토 | `BaseCase.get_chrome_version`, `BaseCase.get_chromium_version` |
| 01-003 | 브라우저 종류 선택 | P2 | 첫 검증은 Chromium에서 진행하고 타 브라우저별 차이는 후속 검증 | `BaseCase.is_chromium`, `get_valid_binary_names_for_browser` |
| 01-004 | 연결 상태 확인 | P2 | 세션이 살아 있는지 진단하는 보조 기능 | `BaseCase.is_connected`, `BaseCase.is_online` |
| 01-005 | 기본 WebDriver 접근 | P1 | 래퍼가 지원하지 않는 표준 동작은 원본 드라이버를 통해 직접 사용 | `BaseCase.driver` |

### 02 브라우저 설정

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 02-001 | 기본 실행 옵션 | P0 | 창 표시와 헤드리스 실행을 구분해 동일한 시나리오를 실행 | `Driver.headless`, `SB.headless` |
| 02-002 | 창 크기·위치 | P2 | 화면 크기와 좌표를 읽고 창을 배치해 반응형 페이지 재현 | `BaseCase.get_screen_rect`, `BaseCase.get_window_rect` |
| 02-003 | 프로필·확장 프로그램 | P2 | 프로필 경로와 확장 로딩은 환경별 설치 및 정리 비용이 발생 | `BaseCase.install_addon`, `add_chrome_ext_dir` |
| 02-004 | 브라우저별 고급 옵션 | P2 | 엔진 인수와 권한 등의 특수 설정은 브라우저별로 검증 | `BaseCase.disable_beforeunload`, `CDPMethods.grant_permissions` |
| 02-005 | 언어·사용자 에이전트 | P2 | 지역화와 클라이언트 식별 정보 설정 및 조회 | `BaseCase.get_locale_code`, `BaseCase.get_user_agent` |
| 02-006 | 시작 속도·렌더링 조정 | P2 | 이미지나 스크립트 로딩 조정은 페이지 동작을 바꿀 수 있어 별도 검증 | `get_driver.disable_gpu`, `get_driver.disable_js` |

### 03 페이지 탐색

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 03-001 | URL 이동 | P0 | 주소를 정규화하고 문서 준비를 기다려 다음 조작을 안정화 | `BaseCase.goto`, `BaseCase.open` |
| 03-002 | 이력 이동·새로고침 | P1 | 뒤로·앞으로·새로고침은 표준 탐색 API로 처리 | `BaseCase.refresh`, `BaseCase.refresh_page` |
| 03-003 | HTML 직접 로딩 | P2 | 문자열 또는 로컬 HTML로 테스트 페이지를 구성하는 보조 경로 | `BaseCase.load_html_string`, `BaseCase.set_content` |

### 04 요소 검색

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 04-001 | 단일 요소 검색 | P0 | CSS 기본값과 XPath 자동 판별을 지원하고 단일 요소를 반환 | `BaseCase.find_element`, `BaseCase.get_element` |
| 04-002 | 여러 요소 검색 | P0 | 목록 수집에 필요한 전체 결과와 가시 요소 필터를 구분 | `BaseCase.find_elements`, `BaseCase.find_visible_elements` |
| 04-003 | 확장 선택자·변환 | P1 | 텍스트 포함 선택자와 CSS 및 XPath 변환은 별도 구문 분석 필요 | `BaseCase.convert_css_to_xpath`, `BaseCase.convert_xpath_to_css` |
| 04-004 | Shadow DOM 탐색 | P2 | 경계마다 검색 컨텍스트를 바꾸는 복합 선택자 지원 | `BaseCase.__get_shadow_element`, `cdp_util.start.expert` |
| 04-005 | 요소 상태 확인 | P0 | 존재와 가시성·활성화·선택 상태를 구분해 조건 분기에 사용 | `BaseCase.is_element_present`, `BaseCase.is_element_visible` |

### 05 요소 조작

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 05-001 | 기본 클릭 | P0 | 가시성과 활성화를 확인한 뒤 클릭하고 필요 시 요소를 다시 조회 | `BaseCase.click`, `BaseCase.click_active_element` |
| 05-002 | 조건·순서별 클릭 | P1 | 조건부·연속·다중 클릭은 기본 클릭을 조합해 처리 | `BaseCase.click_chain`, `BaseCase.slow_click` |
| 05-003 | 링크 검색·클릭 | P1 | 완전 및 부분 일치 링크의 이동과 속성 조회 | `BaseCase.get_link_attribute`, `BaseCase.get_link_text_attribute` |
| 05-004 | 텍스트 교체 | P0 | 기존 값을 지우고 입력하며 끝의 줄바꿈은 제출 동작으로 구분 | `BaseCase.fill`, `BaseCase.type` |
| 05-005 | 텍스트 추가·키 전송 | P0 | 기존 값을 보존하는 입력이 필요해 교체 동작과 분리 | `BaseCase.add_text`, `BaseCase.send_keys` |
| 05-006 | 지우기·포커스·제출 | P1 | 개별 폼 제어는 기본 입력을 보완하며 포커스는 별도 처리 | `BaseCase.clear`, `BaseCase.submit` |
| 05-007 | 체크박스·라디오 | P1 | 현재 상태를 확인하고 필요할 때만 클릭해 중복 전환 방지 | `BaseCase.check_if_unchecked`, `BaseCase.select_if_unselected` |
| 05-008 | 드롭다운 | P1 | 표준 select의 텍스트·값·인덱스 선택과 목록 조회 | `BaseCase.select_option_by_index`, `BaseCase.select_option_by_text` |

### 06 마우스·키보드

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 06-001 | 복합 마우스 조작 | P1 | 호버·더블클릭·우클릭·드래그와 상대 좌표 동작 | `BaseCase.context_click`, `BaseCase.double_click` |
| 06-002 | 스크롤 | P1 | 요소 노출 및 문서의 수직 이동을 명시적으로 제어 | `BaseCase.scroll_to`, `BaseCase.scroll_to_element` |
| 06-003 | 방향키·단축키 | P2 | 키 조합과 방향키로 키보드 중심 UI 조작 | `BaseCase.press_down_arrow`, `BaseCase.press_up_arrow` |
| 06-004 | 데스크톱 좌표·입력 | P2 | 브라우저 밖의 입력은 OS와 표시 환경에 종속 | `BaseCase.get_element_at_x_y`, `BaseCase.get_gui_element_rect` |

### 07 대기 및 안정성

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 07-001 | 제한 시간·실패 처리 | P0 | 대기 한도와 예외에 대상 및 조건을 남겨 무한 대기 방지 | `BaseCase.set_default_timeout`, `SMALL_TIMEOUT` |
| 07-002 | 요소 자동 대기·재탐색 | P0 | 존재·가시성·클릭 가능·사라짐을 구별하고 일시적 DOM 교체에 대응 | `BaseCase.wait_for_element_clickable`, `BaseCase.wait_for_element_visible` |
| 07-003 | 텍스트·속성·복합 대기 | P1 | 특정 값·링크 또는 여러 후보 중 하나가 나타날 때까지 대기 | `BaseCase.wait_for_any_of_elements_visible`, `BaseCase.wait_for_attribute` |
| 07-004 | 페이지 준비 대기 | P0 | 탐색 직후 readyState와 로딩 제한 시간을 확인 | `BaseCase.wait_for_ready_state_complete`, `get_driver.page_load_strategy` |
| 07-005 | 프레임워크별 대기 | P2 | Angular 전용 안정화는 해당 사이트가 있을 때만 필요 | `BaseCase.wait_for_angularjs`, `wait_for_angularjs` |
| 07-006 | 고정 지연 | P2 | 대기 조건 없는 지연은 .NET 표준 시간 함수로 대체 | `BaseCase.sleep`, `BaseCase.wait` |

### 08 데이터 추출

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 08-001 | 페이지 정보·소스 | P0 | 탐색 결과의 제목·현재 주소·전체 HTML을 조회해 수집 결과 확인 | `BaseCase.get_current_url`, `BaseCase.get_origin` |
| 08-002 | 요소 텍스트 | P0 | 가시 텍스트와 DOM textContent를 구분해 결과 추출 | `BaseCase.get_text`, `BaseCase.get_text_content` |
| 08-003 | 속성·프로퍼티·값 | P0 | 입력 후 바뀐 값과 원본 속성을 구분해 조회 | `BaseCase.get_attribute`, `BaseCase.get_property` |
| 08-004 | HTML 파싱·링크 수집 | P2 | 파서와 URL 중복 제거가 필요한 정적 콘텐츠 수집 | `BaseCase.get_beautiful_soup`, `BaseCase.get_unique_links` |

### 09 JavaScript

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 09-001 | 스크립트 실행 | P0 | DOM 조회와 준비 상태 확인에 필요한 인수 전달·결과 반환 | `BaseCase.evaluate`, `BaseCase.execute_script` |
| 09-002 | 비동기 스크립트 | P2 | 콜백 완료와 비동기 시간 제한이 필요한 페이지 대상 | `BaseCase.execute_async_script`, `execute_async_script` |
| 09-003 | DOM 조작 | P1 | 속성·값·가시성·노드 변경은 웹앱 이벤트와 동기화 필요 | `BaseCase.set_attribute`, `BaseCase.set_attributes` |
| 09-004 | 스크립트 클릭·입력 | P1 | 기본 조작과 이벤트 순서가 달라 명시적 대체 동작으로 분리 | `BaseCase.js_click`, `BaseCase.js_click_if_present` |
| 09-005 | 외부 코드·스타일 삽입 | P2 | jQuery와 추가 스타일·메타 태그는 특정 페이지에만 사용 | `BaseCase.activate_jquery`, `BaseCase.jquery_click` |

### 10 창 및 프레임

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 10-001 | 창·탭 전환 | P0 | 새 창과 기존 핸들을 구분하고 원래 창으로 복귀 | `BaseCase.open_new_window`, `BaseCase.switch_to_window` |
| 10-002 | 프레임 전환 | P0 | 중첩 프레임과 부모·기본 문서로의 복귀 처리 | `BaseCase.is_element_in_an_iframe`, `BaseCase.switch_to_frame_of_element` |
| 10-003 | 대화상자 처리 | P0 | 브라우저 경고를 대기 후 수락하거나 취소해 다음 조작을 계속 | `BaseCase.is_alert_present`, `BaseCase.wait_for_and_accept_alert` |
| 10-004 | 프레임 내용 복제 | P2 | 문서 자체를 교체하는 특수 프레임 접근은 상태 복구 비용이 큼 | `BaseCase.set_content_to_default`, `BaseCase.set_content_to_frame` |

### 11 세션 관리

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 11-001 | 쿠키 관리 | P1 | 쿠키 CRUD와 파일 저장·복구 시 도메인과 만료 조건 확인 | `BaseCase.load_cookies`, `BaseCase.save_cookies` |
| 11-002 | 웹 저장소 | P1 | 출처별 로컬·세션 저장소를 구분해 조회 및 수정 | `BaseCase.get_local_storage_item`, `BaseCase.set_local_storage_item` |
| 11-003 | 세션 재사용 | P2 | 테스트 간 세션 공유는 격리·정리 규칙이 필요 | `--rs`, `end_reused_class_session_as_needed` |
| 11-004 | 일회용 인증 코드 | P2 | 시간 기반 코드 생성과 입력은 별도 인증 요구가 있을 때 검토 | `BaseCase.enter_mfa_code`, `BaseCase.get_mfa_code` |

### 12 파일 처리

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 12-001 | 파일 다운로드 | P1 | 다운로드 경로와 파일 완료 여부·내용을 검증 | `BaseCase.download_file`, `BaseCase.get_downloads_folder` |
| 12-002 | 파일 업로드 | P1 | 파일 입력 요소와 숨겨진 선택기 처리 | `BaseCase.choose_file`, `BaseCase.show_file_choosers` |
| 12-003 | PDF 출력·내용 확인 | P2 | 인쇄 지원과 PDF 텍스트 추출은 별도 의존성으로 검토 | `BaseCase.save_as_pdf`, `BaseCase.save_as_pdf_to_logs` |
| 12-004 | 로컬 파일 입출력 | P2 | 일반 파일 및 폴더 작업은 System.IO로 대체 | `BaseCase.create_folder`, `BaseCase.save_file_as` |

### 13 네트워크

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 13-001 | 프록시 설정 | P2 | 서버·PAC·예외 목록과 인증 환경의 호환성 검토 | `sbase --proxy`, `sbase proxy` |
| 13-002 | 네트워크·콘솔 관찰 | P1 | 네트워크 이벤트와 콘솔 로그는 장애 분석에 사용 | `BaseCase.console_log_string`, `BaseCase.start_recording_console_logs` |
| 13-003 | 링크 상태 검사 | P2 | HTTP 상태 검사에는 별도 HTTP 클라이언트 필요 | `BaseCase.assert_link_status_code_is_not_404`, `BaseCase.get_link_status_code` |
| 13-004 | 콘텐츠 필터링 | P2 | 광고 차단 목록과 차단 동작은 지속적 관리 필요 | `BaseCase.ad_block`, `BaseCase.block_ads` |
| 13-005 | 방문·참조 시뮬레이션 | P3 | 일반 자동화 시나리오에 포함되지 않는 부가 도구 | `BaseCase.generate_referral`, `BaseCase.generate_traffic` |

### 14 CDP Mode

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 14-001 | CDP 모드 시작·전환 | 보류 | CDP 연결과 WebDriver 전환의 요구 여부 확인 필요 | `BaseCase.activate_cdp_mode`, `DriverMethods.is_cdp_mode_active` |
| 14-002 | CDP 명령·이벤트 | 보류 | 프로토콜 버전과 이벤트 구독 방식에 따라 호환성 검토 | `BaseCase.execute_cdp_cmd`, `CDPMethods.get_event_loop` |
| 14-003 | 독립 CDP 브라우저·탭 | 보류 | WebDriver 없이 동작하는 동기·비동기 API는 별도 수요 확인 필요 | `Chrome`, `sb_cdp` |

### 15 UC Mode

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 15-001 | UC 실행·연결 관리 | 보류 | 특수 실행 모드와 재연결은 브라우저 버전별 유지 비용 확인 필요 | `--uc`, `BaseCase.uc_open` |
| 15-002 | 특수 페이지 상호작용 | 보류 | 일반 시나리오에서 필요성이 확인되지 않은 별도 호환 영역 | `CDPMethods.click_captcha`, `CDPMethods.solve_captcha` |

### 16 모바일 환경

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 16-001 | 모바일 환경 에뮬레이션 | P2 | 뷰포트·픽셀 비율과 실제 기기 테스트의 범위를 구분 | `get_driver.device_width`, `get_driver.mobile_emulator` |
| 16-002 | 위치·시간대 설정 | P2 | 지역별 콘텐츠 시험에서 필요하며 독립 CDP 시작 인수로 제공 | `cdp_util.start.geoloc`, `cdp_util.start.tzone` |

### 17 테스트 검증

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 17-001 | 요소·텍스트 검증 | P1 | 검증 실패 표현과 메시지는 테스트 프레임워크 선택에 영향 | `BaseCase.assert_any_of_elements_visible`, `BaseCase.assert_attribute` |
| 17-002 | 페이지·값 검증 | P2 | 제목·URL·일반 값 비교는 .NET 테스트 도구로 대체 가능 | `BaseCase.assert_false`, `BaseCase.assert_true` |
| 17-003 | 지연 검증 | P2 | 여러 실패를 모아 종료 시 보고하는 테스트 전용 기능 | `BaseCase.deferred_assert_element`, `BaseCase.deferred_assert_element_present` |
| 17-004 | HTML 품질 검사 | P2 | 문서 구조 및 스크립트 유효성 진단은 별도 분석 도구 대상 | `BaseCase.inspect_html`, `is_html_inspector_activated` |

### 18 시각적 검증

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 18-001 | 스크린샷 | P1 | 장애 재현과 요소 캡처를 위해 파일 저장 규칙 추가 | `BaseCase.save_screenshot`, `BaseCase.save_screenshot_to_logs` |
| 18-002 | 시각 회귀 검사 | P2 | 기준 이미지와 비교 허용 범위 관리가 필요 | `BaseCase.check_window`, `get_visual_baseline_folder` |

### 19 로그 및 보고서

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 19-001 | 실패 증거·로그 | P1 | 실패 원인과 페이지 자료를 저장하며 민감정보 수집을 제한 | `BaseCase.save_data_to_logs`, `BaseCase.save_page_source_to_logs` |
| 19-002 | 대시보드·보고서 | P2 | 실행 결과 집계와 대시보드는 테스트 실행기 도입 후 평가 | `--dashboard`, `HTML_REPORT` |

### 20 테스트 프레임워크

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 20-001 | 테스트 생명주기·픽스처 | 보류 | pytest·nose·unittest 훅을 .NET 테스트 실행기에서 제공할지 검토 | `BaseCase.main`, `BaseCase.skip` |
| 20-002 | BDD 및 Gherkin | P3 | 시나리오 문장과 단계 정의는 BDD 도입 시에만 유지 | `normalize_text`, `open_url` |
| 20-003 | 수동 검증·MasterQA | P3 | 사람의 확인이 필요한 테스트 전용 흐름 | `--verify-delay`, `MasterQA.verify` |
| 20-004 | 테스트 디버그·실행 제어 | P2 | 중단·추적·실패 처리 방식은 실행기에 종속 | `--final-debug`, `--final-trace` |
| 20-005 | 호출 빈도·실행 시간 데코레이터 | P2 | Python 데코레이터가 제공하는 지연과 호출 제한은 요청량 관리에 유용 | `print_runtime`, `rate_limited` |

### 21 병렬 및 원격 실행

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 21-001 | 복수 드라이버·병렬 실행 | P2 | 세션 전환과 병렬 자원 격리 필요 | `BaseCase.get_new_driver`, `BaseCase.switch_to_driver` |
| 21-002 | Grid·원격 실행 | P1 | 원격 주소와 capabilities 전달은 분산 실행 수요에 따라 추가 | `get_driver.protocol`, `get_driver.use_grid` |

### 22 자동화 개발 도구

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 22-001 | 녹화·코드 생성 | 보류 | 녹화 이벤트에서 C# 코드를 생성할지 제품 방향 확인 필요 | `BaseCase.activate_recorder`, `BaseCase.save_recorded_actions` |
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
| 23-005 | 데모·강조·메시지 | P2 | 화면 강조와 설명 메시지는 시연 또는 디버깅에 유용 | `BaseCase.activate_demo_mode`, `BaseCase.deactivate_demo_mode` |

### 24 외부 연동

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 24-001 | MCP 도구 | 보류 | 에이전트용 도구 서버가 제품에 필요한지 확인 필요 | `mcp.close_browser`, `mcp.start_browser` |
| 24-002 | Playwright 연동 | 보류 | 복수 엔진 지원 여부에 따라 별도 런타임 필요 | `raw_basic_async.py`, `raw_basic_sync.py` |
| 24-003 | DB·S3 결과 저장 | P2 | 외부 저장소 연결과 인증 정보 관리 필요 | `--with-db-reporting`, `--with-s3-logging` |
| 24-004 | CI·컨테이너 연동 | P2 | 빌드 및 실행 환경 예제는 배포 대상 선정 후 적용 | `Dockerfile`, `Linuxfile.sh` |

### 25 기타 및 호환성

| ID | 기능 | 권장 | 동작과 판단 근거 | 관련 항목 예시 |
| --- | --- | --- | --- | --- |
| 25-001 | 다국어 API | P3 | 번역 메서드는 원본과 동작이 겹치고 언어별 관리 비용이 큼 | `invalid_run_command`, `sbase translate` |
| 25-002 | CLI·도움말 | P2 | 명령 별칭과 도움말은 CLI 배포 여부에 따라 결정 | `sbase help`, `sbase options` |
| 25-003 | 설정·사용자 변수 | P2 | 환경 설정 파일과 사용자 변수 전달을 .NET 구성 방식과 대조 | `--env`, `set_settings` |
| 25-004 | 문자열 난독화 | P3 | 기존 문자열 호환에만 쓰이며 비밀정보 관리는 별도 처리 | `is_obfuscated`, `str_xor` |
| 25-005 | 내부 지원·호환 도구 | P3 | 리소스·플랫폼·서식·호환 보조 코드는 상위 동작 단위로 재검토 | `deprecated`, `get_dash_pie_png1` |
