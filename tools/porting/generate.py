"""Generate the Korean C# scope review. Python 3.10+, standard library only."""

import argparse
import csv
import io
import re
from collections import Counter

from inventory import CATEGORIES, DOCS, HOLD, ROOT, features, number, scan

RANKS = ["P0", "P1", "P2", "P3", "보류"]
LABELS = ["반드시 포함", "가능하면 포함", "추후 개발", "제외", "추가 검토"]
CHECK = "05-core-checklist.md"
INVENTORY = "02-api-inventory.csv"
EVAL = "04-feature-evaluation.csv"
BASE = "https://www.selenium.dev/selenium/docs/api/dotnet/"
API = """IWebDriver IWebElement ISearchContext By INavigation ITargetLocator
IAlert IJavaScriptExecutor Interactions.Actions ICookieJar ITakesScreenshot
IWindow
Chrome.ChromeDriver Chrome.ChromeOptions Chromium.ChromiumOptions
Chromium.ChromiumDriver Remote.RemoteWebDriver Support.UI.SelectElement
Support.UI.WebDriverWait ITimeouts WebDriver DriverOptions Proxy""".split()


def csvdata(rows):
    buf = io.StringIO(newline="")
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerows(rows)
    return "\ufeff" + buf.getvalue()


def table(cols, rows):
    def line(vals):
        return "| " + " | ".join(map(str, vals)) + " |"

    return "\n".join([line(cols), line(["---"] * len(cols)), *map(line, rows)])


def codes(names):
    return ", ".join(f"`{s}`" for s in sorted(names)) or "없음"


def rank_counts(features, attr):
    counts = Counter(getattr(f, attr) for f in features)
    return " · ".join(f"{rank} {counts[rank]}개" for rank in RANKS)


def read_review(items, content):
    choices = {}
    for line in content.splitlines():
        line = line.strip()
        if not re.match(r"^\|\s*\[", line):
            continue
        fields = [v.strip() for v in line.strip("|").split("|")]
        key = fields[0].strip("[]")
        if key in choices or len(fields) != 9:
            raise ValueError(f"검토표 행 확인 필요 {line}")
        checks = [v.lower() for v in fields[3:8]]
        if set(checks) - {"[ ]", "[x]"} or checks.count("[x]") > 1:
            raise ValueError(f"{key} 항목에서 하나만 선택하세요.")
        choices[key] = (
            RANKS[checks.index("[x]")] if "[x]" in checks else "",
            fields[8],
        )
    if content and choices.keys() != {f.id for f in items.values()}:
        raise ValueError("이전 검토표의 ID와 형식을 확인하세요.")
    for f in items.values():
        f.choice, f.memo = choices.get(f.id, ("", ""))
        f.final = f.choice or f.rank
        f.required_by = set()
    for root in items.values():
        if root.final != "P0":
            continue
        todo = list(root.deps)
        while todo:
            dep = items[todo.pop()]
            if dep.choice and dep.choice != "P0":
                raise ValueError(
                    f"{root.id}에 필수인 {dep.id}의 선택이 충돌합니다."
                )
            dep.required_by.add(root.id)
            dep.final = "P0"
            todo.extend(dep.deps)


def checklist(fs):
    parts = [
        "# Chrome 자동화·크롤링 DLL 검토표",
        "Google Chrome 전용 C# DLL에 CDP와 UC Mode를 우선 반영했습니다. "
        "이 세 가지 명시적 요구를 표시하고 세부 구현 범위는 권장값으로 남겼습니다. "
        "[첫 버전 권장안](06-mvp-scope.md)에서 동작별 범위를 확인하세요.",
        "먼저 14-003의 독립 CDP 실행이 첫 버전에 필요한지 확인하세요. "
        "파일 수집은 12-001, 여러 브라우저의 동시 실행은 21-001, "
        "프레임 안의 자료는 10-002를 검토하세요. 해당 업무가 첫 배포의 필수 조건이면 P0로 올립니다.",
        "한 행에서 한 칸만 `[x]`로 바꾸고 근거 칸에 필요한 업무를 적습니다. "
        "빈 행은 권장값을 유지합니다. 근거에 세로줄 문자는 사용할 수 없습니다. "
        "분석 도구가 있는 저장소 루트에서 `python tools/porting/generate.py`를 실행하면 "
        "선택과 근거를 보존하고 평가표와 범위를 갱신합니다. "
        "필수 의존 기능을 명시적으로 제외하면 파일을 쓰기 전에 충돌을 알립니다.",
        "열 순서는 P0, P1, P2, P3, 보류입니다. 권장은 사용자가 내린 결정과 별도로 유지합니다.",
    ]
    for i, cat in enumerate(CATEGORIES, 1):
        rows = [
            [
                f"[{f.id}]",
                f.name,
                f.rank,
                *("[x]" if f.choice == rank else "[ ]" for rank in RANKS),
                f.memo,
            ]
            for f in fs
            if f.key // 100 == i
        ]
        parts.extend(
            [
                f"## {i:02} {cat}",
                table(["ID", "기능", "권장", *LABELS, "업무 근거"], rows),
            ]
        )
    return "\n\n".join(parts)


def reconcile(rows):
    reports = []
    for name, filename, prefix, owners in [
        ("BaseCase", "method_summary", "self", {"BaseCase"}),
        ("CDP", "cdp_mode_methods", "sb", {"CDPMethods", "cdp"}),
        ("CDP 요소", "cdp_mode_methods", "element", {"element", "Element"}),
    ]:
        doc = (ROOT / f"help_docs/{filename}.md").read_text()
        refs = set(re.findall(r"\b" + prefix + r"\.(\w+)\(", doc)) - {"METHOD"}
        impl = {
            r[3].split(".")[-1]
            for r in rows
            if r[1] in ("메서드", "동적 연결", "문서화된 내부 API")
            and r[3].split(".")[0] in owners
            and r[3]
            not in ("BaseCase.cdp", "cdp.driver", "cdp.browser", "cdp.tab")
        }
        reports.append(
            f"**{name}** · [{filename}.md](../../help_docs/{filename}.md)에서 "
            f"호출명 {len(refs)}개 중 {len(refs & impl)}개 연결. "
            f"구현 연결 미확인 항목은 {codes(refs - impl)}."
        )
        if prefix != "element":
            reports.append(
                f"문서의 {prefix} 호출 패턴 밖에 있는 코드 이름 {len(impl - refs)}개 "
                + codes(impl - refs)
            )
    opts = {
        r[3] for r in rows if r[1] == "실행 옵션" and r[2] == "pytest_plugin"
    }
    doc = (ROOT / "help_docs/customizing_test_runs.md").read_text()
    refs = set(re.findall(r"--[a-zA-Z][\w-]*", doc))
    reports.append(
        f"[실행 옵션 문서](../../help_docs/customizing_test_runs.md)의 긴 옵션 "
        f"{len(refs)}개 중 {len(opts & refs)}개가 pytest 플러그인과 일치합니다. "
        f"등록 목록 밖의 표기 {codes(refs - opts)}에는 pytest 자체·다른 플러그인·"
        "브라우저 플래그도 포함됩니다. 반대 방향으로는 "
        f"{len(opts - refs)}개 표기가 문서에 그대로 나오지 않습니다. "
        "별칭을 포함한 모든 등록 표기는 대조표에서 확인할 수 있습니다."
    )
    return "\n\n".join(reports)


def examples(f):
    return sorted(
        {p for r in f.rows for p in r[8].split()},
        key=lambda p: ("offline_examples/" not in p, p),
    )


def samples(f):
    preferred = {
        101: ["SB", "Driver"],
        201: ["SB.headless", "Driver.headless"],
        301: ["BaseCase.goto", "BaseCase.open"],
        401: ["BaseCase.find_element", "BaseCase.get_element"],
        402: ["BaseCase.find_elements", "BaseCase.find_visible_elements"],
        404: ["BaseCase.__get_shadow_element"],
        501: ["BaseCase.click"],
        504: ["BaseCase.type", "BaseCase.fill"],
        505: ["BaseCase.send_keys", "BaseCase.add_text"],
        701: ["BaseCase.set_default_timeout", "SMALL_TIMEOUT"],
        702: [
            "BaseCase.wait_for_element_visible",
            "BaseCase.wait_for_element_clickable",
        ],
        1403: ["cdp_util.start.headless", "Chrome", "sb_cdp"],
        1501: ["--uc", "BaseCase.uc_open"],
        1902: ["--dashboard", "HTML_REPORT"],
        2003: ["MasterQA.verify", "--verify-delay"],
        2402: ["raw_basic_sync.py", "raw_basic_async.py"],
        2403: ["--with-db-reporting", "--with-s3-logging"],
        2501: ["sbase translate", "sbase"],
        2502: ["sbase help", "sbase options"],
    }
    names = {r[3] for r in f.rows}
    pool = [s for s in preferred.get(f.key, []) if s in names]
    for prefix in ("BaseCase.", "DriverMethods.", "CDPMethods.", "mcp."):
        pool.extend(
            r[3]
            for r in f.rows
            if r[3].startswith(prefix) and r[1] in ("메서드", "MCP 도구")
        )
    pool.extend(
        r[3]
        for r in f.rows
        if r[1] in ("실행 옵션", "CLI", "실행 인수", "함수")
    )
    return list(dict.fromkeys(pool)) or sorted(names)


def catalog(fs, rows, stats):
    parts = [
        "# SeleniumBase 전체 기능 목록",
        f"Python SeleniumBase 4.60.4 · Selenium 4.55.0 · 기준 코드 `2bfd82a3`. "
        f"25개 분야의 **{len(fs)}개 기능군**을 Google Chrome 전용 C# DLL 관점에서 평가했습니다. "
        "웹 자동화와 크롤링을 주목적으로 하며 CDP 및 UC Mode를 우선합니다. "
        "한 기능군 안의 개별 동작과 여러 호출 방식은 [상세 대조표](02-api-inventory.csv)에 남겼습니다.",
        "[.NET 비교](03-dotnet-comparison.md) · "
        "[평가표](04-feature-evaluation.csv) · "
        "[선택 입력](05-core-checklist.md) · [첫 버전 권장안](06-mvp-scope.md)",
        "## 조사 범위와 중복 처리",
        f"패키지·진입점 Python 파일 {stats['분석 Python 파일']}개와 예제 "
        f"{stats['예제 Python 파일']}개를 분석했습니다. "
        f"상세 대조표 {len(rows):,}행은 옵션 별칭과 BDD 문장까지 포함한 노출·구현 위치 수입니다. "
        f"BaseCase, DriverMethods, CDPMethods의 직접 정의 메서드 {stats['원본 메서드']}개는 "
        f"같은 클래스의 위임과 별칭을 합치면 대표 메서드 {stats['대표 메서드']}개입니다. "
        "이후 실행 방식이 달라도 같은 사용자 목적에 기여하면 같은 기능군에 배치했습니다.",
        "예를 들어 goto와 visit은 open으로, type과 fill은 update_text로 이어집니다. "
        "send_keys는 기존 값을 보존합니다. BaseCase.get은 URL과 선택자 분기를 모두 기록하며 "
        "CDP의 get은 URL 이동으로 처리합니다. 동일 그룹의 모든 인수와 반환값이 같다는 의미는 없습니다.",
        table(
            ["대조표 행 유형", "건수"],
            sorted(Counter(r[1] for r in rows).items()),
        ),
        "세부 표의 ID가 두 개면 두 기능에서 모두 참조합니다. 연결 대상은 직접 위임·문서상 별칭·"
        "동적 할당 또는 옵션 대표 표기입니다. 대표 메서드는 세 주요 클래스 기준입니다. "
        "경로 끝 숫자는 정의 또는 등록문의 시작 줄입니다. 설정값과 키는 복사하지 않습니다.",
        "### 해석 한계",
        "Git에서 추적하는 Python 정의와 정적으로 확인되는 연결을 조사했습니다. 일반 내부 함수는 "
        "모듈 용도에 따라 묶고 Shadow DOM 등 숨은 동작을 별도로 추적했습니다. 외부 라이브러리에서 "
        "그대로 상속한 API는 기본 WebDriver 접근으로 묶었습니다. 동적 문자열, 외부 플러그인, "
        "실행 시점의 옵션 조합에는 누락 가능성이 있습니다. 스크립트·하위 명령 옵션 참조에는 "
        "다른 실행기에 전달하는 문자열도 포함됩니다.",
        "예제 열은 동명 호출·키워드 인수·옵션 문자열이 있는 파일 수와 경로입니다. 실제 객체 타입이나 "
        "업무 사용 빈도를 추론하지 않습니다. CDP와 UC Mode가 P0여도 두 모드의 모든 메서드가 "
        "포함되는 것은 아닙니다. 예를 들어 15-001의 세션 관리와 15-002의 특수 동작을 구분합니다.",
        "## 문서와 코드 대조",
        reconcile(rows),
        "함수명 비교는 문서의 호출 형태에 한정됩니다. 주석의 별칭·생명주기 메서드·속성과 "
        "비동기 메서드는 차이를 만들 수 있습니다. CDP 요소는 문서에서 코드 방향으로 검사합니다.",
        "## 분야별 기능",
        f"권장 등급은 {rank_counts(fs, 'rank')}입니다. "
        "표의 API·옵션은 예시이며 실제 채택 범위는 첫 버전 문서에서 정합니다.",
    ]
    for i, cat in enumerate(CATEGORIES, 1):
        data = [
            [f.id, f.name, f.rank, f.note, codes(samples(f)[:2])]
            for f in fs
            if f.key // 100 == i
        ]
        parts.extend(
            [
                f"### {i:02} {cat}",
                table(
                    [
                        "ID",
                        "기능",
                        "권장",
                        "동작과 판단 근거",
                        "관련 항목 예시",
                    ],
                    data,
                ),
            ]
        )
    return "\n\n".join(parts)


def evaluation(fs):
    rows = [
        [
            "ID",
            "분야",
            "기능",
            "영문",
            "필수성",
            "시나리오",
            "기반성",
            "추가 가치",
            "용이성",
            "점수",
            "권장",
            "사용자 선택",
            "등급",
            "필수 의존",
            "구현 난이도",
            "유지 부담",
            "Selenium .NET",
            "대응 API",
            "동작 및 선정 근거",
            "업무 근거",
            "대표 원본 항목",
            "대조표 행수",
            "예제 후보 수",
            "예제 후보",
        ]
    ]
    for f in fs:
        refs = examples(f)
        cost = "상" if f.axes[-1] <= 2 else "중" if f.axes[-1] == 3 else "하"
        maintenance = (
            "상"
            if f.key in HOLD or f.key in {203, 403, 604, 1304, 1802}
            else cost
        )
        rows.append(
            [
                f.id,
                CATEGORIES[f.key // 100 - 1],
                f.name,
                f.en,
                *f.axes,
                f.score,
                f.rank,
                f.choice,
                f.final,
                " ".join(map(number, f.deps)),
                cost,
                maintenance,
                f.support,
                f.net,
                f.note,
                f.memo or "미확인",
                ", ".join(samples(f)[:5]),
                len(f.rows),
                len(refs),
                " ".join(refs[:3]),
            ]
        )
    return csvdata(rows)


def comparison(fs):
    links = []
    for name in API:
        folder = (
            "support" if name == "Support.UI.SelectElement" else "webdriver"
        )
        links.append(f"[{name}]({BASE}{folder}/OpenQA.Selenium.{name}.html)")
    return "\n\n".join(
        [
            "# Selenium .NET 재사용 검토",
            "Phase 0에서 Selenium 4 계열의 공식 .NET API 문서를 바탕으로 재사용 범위를 "
            "조사했습니다. 당시에는 C# 코드를 컴파일하거나 Selenium .NET 버전별 동작을 "
            "시험하지 않았습니다. Python 패키지의 버전 번호는 .NET 패키지 선택과 독립적입니다.",
            "Phase 1에서는 세 대상 프레임워크로 라이브러리를 빌드하고 .NET 10에서 DLL 로드를 "
            "확인했습니다. 이때 라이브러리에 `Selenium.WebDriver`를 추가하지 않았으므로 "
            "아래 API의 실제 연동은 별도 검증이 필요합니다. "
            "[빌드 및 테스트 현황](11-development-progress.md#5-빌드-및-테스트-현황)",
            "기본 제공은 표준 API로 주요 동작을 수행할 수 있는 경우, 부분 제공은 별도 기본값·"
            "대기·상태 관리 등이 필요한 경우입니다. 미제공은 Selenium .NET에 동일한 고수준 기능이 "
            "없다는 뜻입니다. 확인 필요는 대상 엔진이나 버전 검증이 남은 기능입니다.",
            "## Chrome 전용 DLL의 두 실행 경로",
            "호출 프로젝트는 하나의 세션 API로 탐색·대기·조회·클릭을 수행합니다. "
            "아래 표의 Selenium .NET 지원 여부는 WebDriver를 사용하는 경로 기준입니다. "
            "독립 CDP의 구현 가능성은 별도로 검증합니다.",
            table(
                ["기능", "재사용 범위", "별도 검증"],
                [
                    ["14-002 명령·이벤트", "ChromeDriver의 CDP 명령과 DevTools 세션",
                     "명령 응답, 이벤트 구독·해제, Chrome 버전 호환성"],
                    ["15-001 UC Mode", "Chrome 옵션과 일반 WebDriver 조작",
                     "Selenium .NET에 UC 전용 API가 없어 실행·연결 해제·복구를 별도 검증"],
                    ["14-001 UC에서 CDP 전환", "기존 탭의 탐색·조회 동작",
                     "같은 탭과 문서 상태 유지, 재연결 시 이벤트 중복 방지"],
                    ["14-003 Pure CDP", "공통 모델·시간 제한·수집 규칙",
                     "ChromeDriver 없는 연결, 탭 선택, 명령 처리와 자원 정리"],
                ],
            ),
            "원본에서 [UC 연계와 독립 실행](../../examples/cdp_mode/ReadMe.md)은 "
            "서로 다른 시작 방식입니다. ChromeDriver에서 CDP 명령 하나를 실행할 수 있다는 사실만으로 "
            "독립 실행이나 [UC Mode](../../help_docs/uc_mode.md) 호환성을 판단할 수 없습니다.",
            "## WebDriver 경로에서 재사용할 부분",
            "1. ChromeDriver 사용 시 ChromeOptions와 "
            "[Selenium Manager](https://www.selenium.dev/documentation/"
            "selenium_manager/)의 적용 범위를 확인합니다.\n"
            "2. By.CssSelector와 By.XPath를 사용합니다. 선택자 판별, 조건별 제한 "
            "시간, stale 요소 재조회는 "
            "래퍼에서 처리합니다. 암시적 대기와 명시적 대기를 중첩하지 않습니다.\n"
            "3. IWebElement.Clear와 SendKeys를 조합해 교체와 추가를 구분합니다. "
            "Click이 이미 전달됐는지 "
            "불명확하면 중복 제출을 막기 위해 자동 재클릭하지 않습니다.\n"
            "4. IJavaScriptExecutor와 ITargetLocator는 표준 API를 사용하고 문서 준비·창 핸들·"
            "탭 복귀 조건만 추가합니다. 프레임 전환과 대화상자 조작은 P1입니다.",
            "## 전체 대조",
            table(
                [
                    "ID",
                    "기능",
                    "기본 지원",
                    "관련 API 또는 기술",
                    "추가 동작과 제약",
                ],
                [[f.id, f.name, f.support, f.net, f.note] for f in fs],
            ),
            "## 확인한 공식 .NET 레퍼런스",
            " · ".join(links),
            "Python의 기본 Selenium 사용 예와 래퍼 사용 예는 "
            "[마이그레이션 예제](../../examples/migration/"
            "raw_selenium/ReadMe.md)에서 비교할 수 있습니다.",
        ]
    )


# Limit P0 to the specified behavior within each family.
BOUNDARIES = {
    101: "Chrome 세션을 생성하고 종료·예외·취소 시 DLL이 연 자원만 해제",
    104: "Chrome 종료, WebDriver 연결 해제, CDP 채널 단절을 구분",
    201: "Chrome 경로와 헤드리스 여부를 호출자가 지정하고 미지원 조합을 명시",
    301: "URL 탐색 후 문서 준비 확인, 요소 탐색과 명시적으로 분리",
    401: "CSS 기본값과 XPath 판별, 첫 요소 반환",
    402: "여러 요소 반환, 결과가 없으면 빈 목록",
    405: "존재·가시성·활성화·선택 상태 구분",
    501: "일반 클릭과 필요 시 화면 안으로 스크롤, 중복 제출 방지",
    504: "기존 값 삭제 후 입력, 끝의 줄바꿈 제출은 한 번만 수행",
    602: "요소나 목록 끝으로 스크롤하고 추가 로딩 여부를 호출자가 판정할 수 있게 함",
    701: "호출별 취소·시간 초과·연결 실패를 구분하고 조건과 경과 시간 반환",
    702: "존재·가시성·클릭 가능·사라짐 대기, DOM 교체 시 제한 시간 안에 재조회",
    703: "특정 문구·속성 또는 목록 개수 변화 대기, 결과 없음과 시간 초과 구분",
    704: "페이지 로딩 제한과 document.readyState 확인",
    801: "현재 URL·제목·페이지 HTML 읽기",
    802: "보이는 텍스트와 DOM textContent 구분",
    803: "HTML 속성·DOM 프로퍼티·현재 입력값 구분",
    804: "렌더링된 문서에서 HTTP(S) 링크를 절대 주소로 바꾸고 순서를 유지해 중복 제거",
    901: "페이지 스크립트에 인수 전달 후 결과 반환",
    1001: "창·탭 열기, 전환, 닫기, 원래 핸들 복귀",
    1101: "세션 안에서 쿠키 조회·추가·삭제, 파일 자동 저장은 제외",
    1302: "요청별 URL·응답 상태·완료 또는 실패를 관찰, 본문·인증 정보 자동 저장 제외",
    1401: "UC에서 CDP 제어로 전환 후 같은 탭·주소·입력값 유지, WebDriver 복귀 확인",
    1402: "명령과 응답을 대응시키고 이벤트 구독·해제 및 연결 종료 시 대기 작업 정리",
    1403: "ChromeDriver 없이 세션을 시작해 탭 탐색·요소 조회·수집 후 종료",
    1501: "UC 시작·연결 해제·재연결·종료 검증, 호환 실패 시 원인을 호출자에게 전달",
}


def scope(fs):
    count = sum(bool(f.choice) for f in fs)
    parts = [
        "# Chrome 자동화·크롤링용 C# DLL 첫 버전",
        "**Google Chrome만 지원**하며 다른 C# 프로젝트가 참조하는 DLL로 배포합니다. "
        "최우선 기능은 **CDP와 UC Mode**입니다. 핵심 사용 흐름은 검색 조건 입력, "
        "목록 갱신 대기, 상세 페이지 수집, 결과 반환과 세션 종료입니다.",
        f"{rank_counts(fs, 'final')} · [검토표](05-core-checklist.md)에 명시한 선택 "
        f"{count}개 외에는 기술적 권장값을 사용했습니다.",
        "## 가장 먼저 검증할 범위",
        "1. **UC Mode와 CDP 전환** — UC로 연 탭의 입력값을 CDP에서 읽고 "
        "WebDriver 연결을 복구한 뒤에도 동일한 문서를 확인합니다. "
        "이 흐름이 첫 기술 검증 대상입니다.\n"
        "2. **독립 CDP 실행** — ChromeDriver 없이 같은 수집 작업을 수행하는 경로도 "
        "P0로 권장합니다. "
        "UC 세션 안에서만 CDP를 쓴다면 14-003을 P1으로 내려도 전환 기능은 유지됩니다.\n"
        "3. **동적 페이지 수집** — 스크롤과 목록 변화 대기, 링크 중복 제거, "
        "탭 전환, 도메인별 쿠키, 네트워크 응답 상태를 공통 사용 흐름으로 묶습니다.",
        "## DLL과 호출 프로젝트의 역할",
        "**DLL**은 호출자가 선택한 모드에서 하나의 세션을 관리합니다. "
        "비동기 호출, 취소와 제한 시간, 명시적 자원 해제를 권장합니다. "
        "DLL은 URL·텍스트·속성·이벤트 등을 반환하며 "
        "공개 API는 특정 드라이버 타입에 의존하지 않도록 설계합니다.",
        "**호출 프로젝트**는 방문할 주소, 페이지 순회·종료 조건, 수집 속도, 데이터 저장, "
        "작업 예약과 병렬 실행 정책을 정합니다. 독립 CLI, 테스트 실행기, 보고서 UI는 제외합니다.",
        "## 이전 권장안에서 달라진 점",
        "기존 19개 중 16개를 유지했습니다. 연결 상태 확인, 스크롤, 결과 변화 대기, 링크 추출, "
        "쿠키, 네트워크 관찰과 CDP·UC 네 가지 기능을 추가했습니다. "
        "개별 키 전송, 프레임 전환, 대화상자 직접 조작은 P1으로 옮겼습니다. "
        "UC의 특수 페이지 상호작용과 사이트별 탐지 회피 보장은 포함하지 않습니다.",
        "## 평가 방법",
        "각 축은 0~5점이며 0은 해당 없음, 3은 일부 흐름에 필요, 5는 대표 흐름에 "
        "필수이거나 영향이 큰 경우입니다. 필수성×6 + 시나리오 활용도×5 + 기반성×4 + "
        "SeleniumBase 추가 가치×3 + 구현·유지 용이성×2로 계산합니다. "
        "시나리오 점수는 Chrome에서 모드 전환과 동적 목록 수집을 가정한 기술 판단입니다. "
        "실제 사용 빈도는 미확인입니다. 용이성 4~5는 난이도 하, "
        "3은 중, 0~2는 상으로 보고 엔진·화면·외부 계약 변화에 취약한 항목은 유지 부담을 높였습니다.",
        "80점 이상 P0, 60~79점 P1, 40~59점 P2, 40점 미만 P3입니다. "
        "보류는 추가 판단이 필요할 때 선택합니다. "
        "사용자 선택이 권장 등급에 우선하며 P0의 필수 의존 기능도 P0로 올립니다. "
        "아래 표의 인수 조건이 구현 범위입니다. 각 기능군의 모든 API나 별칭을 복제하지 않습니다.",
        "## P0 필수 동작",
        table(
            ["ID", "기능", "점수", "필수 의존", "인수 조건", "선정 기준"],
            [
                [
                    f.id,
                    f.name,
                    f.score,
                    " ".join(map(number, f.deps)) or "—",
                    BOUNDARIES.get(f.key, f.note),
                    "직접 선택"
                    if f.choice
                    else "필수 의존 " + ", ".join(sorted(f.required_by))
                    if f.rank != "P0"
                    else "권장",
                ]
                for f in sorted(
                    fs, key=lambda f: f.key not in (1401, 1402, 1403, 1501)
                )
                if f.final == "P0"
            ],
        ),
        "## 첫 버전에서 빠지는 기능",
        "아래는 각 기능의 우선순위와 사유입니다. 점수의 세부 항목과 .NET 지원 여부는 "
        "[평가표](04-feature-evaluation.csv)에서 확인할 수 있습니다.",
    ]
    for rank, label in zip(RANKS[1:], LABELS[1:]):
        subset = [f for f in fs if f.final == rank]
        if subset:
            parts += [
                f"### {rank} · {label}",
                table(
                    ["ID", "기능", "점수", "판단 근거"],
                    [
                        [f.id, f.name, f.score, f.memo or f.note]
                        for f in subset
                    ],
                ),
            ]
    parts += [
        "## 대표 시나리오와 회귀 검증",
        "Phase 1에서는 솔루션 안의 테스트와 콘솔 예제가 프로젝트 참조를 통해 "
        ".NET 10용 `SeleniumBase.dll`을 로드하는 것까지 확인했습니다. "
        "외부 프로젝트에서 배포용 DLL을 독립적으로 사용하는 검증(V08)과 Chrome 실행, "
        "CDP·UC Mode 동작 검증은 남아 있습니다. "
        "[기술 검증 현황](11-development-progress.md#4-기술-검증-현황)",
        "아래 C# 인수 테스트는 실제 Chrome과 로컬 테스트 페이지로 확인합니다.",
        table(
            ["흐름", "관찰할 결과"],
            [
                [
                    "별도 C# 프로젝트에서 DLL 참조",
                    "Python과 테스트 실행기 없이 Chrome 세션을 열고 결과 목록을 받은 뒤 해제",
                ],
                [
                    "UC → CDP → WebDriver",
                    "탭·주소·입력값이 유지되고 재연결 후 같은 이벤트가 중복 전달되지 않음",
                ],
                [
                    "Pure CDP 단독 실행",
                    "ChromeDriver 없이 같은 로컬 목록을 조회해 UC 경로와 같은 결과를 반환",
                ],
                [
                    "스크롤 → 추가 로딩 → 링크 수집",
                    "상대·절대 주소로 중복된 링크는 한 번만 반환하고 빈 목록과 대기 실패를 구분",
                ],
                [
                    "네트워크와 세션 격리",
                    "응답 성공·오류를 요청과 연결하고 구독 해제 뒤 통지를 중지하며 다른 세션에 쿠키가 섞이지 않음",
                ],
                [
                    "실행 → 이동 → 입력 → 클릭 → 추출 → 종료",
                    "로컬 데모에서 old를 new로 교체한 뒤 !를 추가하면 new!가 되고 "
                    "Click Me를 누르면 This Text is Purple이 표시됨",
                ],
                [
                    "동적 DOM",
                    "지연 표시·교체된 요소는 다시 찾고 영구 누락은 시간 내 실패하며 실패 원인이 남음",
                ],
                [
                    "탐색과 검색",
                    "CSS와 XPath로 같은 요소를 찾고 숨김과 부재를 구분하며 URL과 제목이 일치함",
                ],
                [
                    "목록 → 상세 탭 → 목록",
                    "상세 탭을 닫은 뒤 기존 목록 탭의 같은 위치에서 수집을 계속함",
                ],
                [
                    "실패와 정리",
                    "통신 오류 시 재제출하지 않고 취소·Chrome 종료 시 대기 작업과 구독을 정리함",
                ],
            ],
        ),
        "### 기존 Python 검증 기록",
        "[로컬 검증 스크립트](../../tools/porting/smoke.py)는 "
        "[기존 HTML](../../examples/offline_examples/demo_page.html)을 "
        "루프백 HTTP로 제공해 입력·클릭·JavaScript 제목 조회, CSS·XPath, 지연된 DOM 교체, "
        "중첩 프레임, 경고 수락·취소, 탭 복귀를 검증합니다.",
        "기준 조사 당시 Linux의 헤드리스 Chromium 156에서 로컬 HTTP 흐름은 통과했습니다. "
        "기존 offline_examples 7건은 경고 처리와 사용자 에이전트 2건 통과, "
        "request fixture 2건에서 data URL 차단 메시지, HTML 문자열 1건에서 입력란 가시성 오류, "
        "데모와 확장 드라이버 2건에서 data 이미지 가시성 오류가 있었습니다. "
        "이 기록은 이전 일반 WebDriver 동작 확인에 한정됩니다. CDP와 UC Mode는 별도로 검증해야 합니다.",
        "## 재현 방법",
        "저장소 루트에서 Python 3.10 이상과 Git으로 실행합니다. 목록 생성에는 패키지 설치가 필요 없습니다.",
        "```bash\npython tools/porting/generate.py\n"
        "python tools/porting/generate.py --check\n"
        "python tools/porting/test_inventory.py\n```",
        "브라우저 검증에는 SeleniumBase가 설치된 가상 환경, Chromium, 호환 드라이버가 필요합니다.",
        "```bash\npython tools/porting/smoke.py\n"
        "(cd examples && python -m pytest offline_examples "
        "--headless --browser=chrome -q)\n```",
        "분류·점수 수정은 [기능 정의](../../tools/porting/features.txt)와 "
        "[옵션 매핑](../../tools/porting/groups.txt)에서 관리합니다. 검토표의 선택과 업무 근거 외에는 "
        "생성 결과를 직접 편집하면 재생성 시 덮어씁니다.",
    ]
    return "\n\n".join(parts)


def render():
    items = features()
    rows, stats = scan(items)
    if any(not f.rows for f in items.values()):
        raise ValueError("연결된 근거가 없는 기능이 있습니다.")
    review = DOCS / CHECK
    content = review.read_text() if review.exists() else ""
    if review.exists() and not content.strip():
        raise ValueError("검토표가 비어 있어 갱신을 중단합니다.")
    read_review(items, content)
    fs = list(items.values())
    inventory = [
        [
            "ID",
            "종류",
            "노출 위치",
            "API",
            "매개변수명",
            "연결 대상",
            "원본 경로와 줄",
            "예제 후보 수",
            "예제 후보",
            "대표 메서드",
        ],
        *rows,
    ]
    return {
        "01-feature-catalog.md": catalog(fs, rows, stats),
        INVENTORY: csvdata(inventory),
        "03-dotnet-comparison.md": comparison(fs),
        EVAL: evaluation(fs),
        CHECK: checklist(fs),
        "06-mvp-scope.md": scope(fs),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="check without writing"
    )
    args = parser.parse_args()
    changes = []
    for name, source in render().items():
        path = DOCS / name
        data = (source.rstrip("\n") + "\n").encode()
        if not path.exists() or path.read_bytes() != data:
            changes.append(name)
            if not args.check:
                DOCS.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    if args.check and changes:
        raise SystemExit("갱신 필요 " + ", ".join(changes))
    print("갱신 " + ", ".join(changes) if changes else "6개 문서 일치")


if __name__ == "__main__":
    main()
