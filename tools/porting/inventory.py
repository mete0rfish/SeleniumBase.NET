"""Extract SeleniumBase surfaces without importing or executing the package."""

import ast
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DOCS = ROOT / "docs/porting"
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
PRIMARY = {"BaseCase", "DriverMethods", "CDPMethods"}
CATEGORIES = [
    "브라우저 관리",
    "브라우저 설정",
    "페이지 탐색",
    "요소 검색",
    "요소 조작",
    "마우스·키보드",
    "대기 및 안정성",
    "데이터 추출",
    "JavaScript",
    "창 및 프레임",
    "세션 관리",
    "파일 처리",
    "네트워크",
    "CDP Mode",
    "UC Mode",
    "모바일 환경",
    "테스트 검증",
    "시각적 검증",
    "로그 및 보고서",
    "테스트 프레임워크",
    "병렬 및 원격 실행",
    "자동화 개발 도구",
    "부가 기능",
    "외부 연동",
    "기타 및 호환성",
]
HOLD = set()
HELPERS = {
    "verify_pyautogui_has_a_headed_browser": 604,
    "make_css_match_first_element_only": 401,
    "has_attribute": 405,
    "get_mfa_code": 1104,
    "fix_url_as_needed": 301,
    "normalize_locale": 205,
    "is_cdp_swap_needed": 1401,
    "reconnect_if_disconnected": 1501,
    "fix_playwright_node_compatibility": 2402,
    "check_if_time_limit_exceeded": 701,
    "is_using_uc": 1501,
    "add_chrome_ext_dir": 203,
    "rate_limited": 2005,
    "print_runtime": 2005,
    "retry_on_exception": 702,
    "runtime_limit": 701,
    "get_remote_driver": 2102,
    "looks_like_a_page_url": 301,
    "is_in_frame": 1002,
    "updated_get": 301,
    "log_d": 1901,
    "get_valid_binary_names_for_browser": 103,
}
HELPER_PATTERNS = {
    "pyautogui": 604,
    "html_inspector": 1704,
    "jquery_confirm": 2304,
    "jquery": 905,
    "drag_and_drop": 601,
    "selector": 401,
    "valid_by": 401,
    "driver_on_path": 102,
    "driver_version": 102,
    "driver_dir": 102,
    "driver_executable": 102,
}


def number(k):
    return f"{k // 100:02}-{k % 100:03}"


def group_maps():
    for group in (HERE / "groups.txt").read_text().split("\n\n"):
        names = {}
        for line in group.splitlines()[1:]:
            code, *items = line.split()
            for item in items:
                if item in names:
                    raise ValueError(item)
                names[item] = int(code)
        yield names


OPTIONS, COMMANDS, MODULES = group_maps()


class Feature:
    def __init__(self, line):
        key, self.name, self.en, axes, deps, net, self.note, pattern = (
            line.split("|", 7)
        )
        self.key = int(key)
        self.id = number(self.key)
        self.deps = [] if deps == "-" else list(map(int, deps.split()))
        self.axes = list(map(int, axes))
        if len(self.axes) != 5 or max(self.axes) > 5:
            raise ValueError(line)
        self.score = sum(a * b for a, b in zip(self.axes, (6, 5, 4, 3, 2)))
        self.rank = (
            "보류"
            if self.key in HOLD
            else "P0"
            if self.score >= 80
            else "P1"
            if self.score >= 60
            else "P2"
            if self.score >= 40
            else "P3"
        )
        self.support = {
            "=": "기본 제공",
            "+": "부분 제공",
            "-": "미제공",
            "?": "확인 필요",
        }[net[0]]
        self.net = net[1:] or "—"
        self.pattern = (
            re.compile(pattern.replace(" ", "|")) if pattern else None
        )
        self.rows = []


def features():
    result = {}
    for line in (HERE / "features.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            f = Feature(line)
            if f.key in result:
                raise ValueError(line)
            result[f.key] = f

    def require(key, seen):
        if key in seen:
            raise ValueError(f"Dependency cycle {key}")
        for dep in result[key].deps:
            if result[key].rank == "P0":
                result[dep].rank = "P0"
            require(dep, seen | {key})

    for k in result:
        require(k, set())
    return result


def tracked(*patterns):
    return subprocess.check_output(
        ["git", "ls-files", "--", *patterns], cwd=ROOT, text=True
    ).splitlines()


def parse(path):
    return ast.parse((ROOT / path).read_text(encoding="utf-8-sig"), path)


def calls():
    files = defaultdict(set)
    for path in tracked("examples/*.py"):
        for n in ast.walk(parse(path)):
            if isinstance(n, ast.Call):
                name = getattr(n.func, "attr", getattr(n.func, "id", None))
                if name:
                    files[name].add(path)
                    for kw in n.keywords:
                        if kw.arg:
                            files[f"{name}.{kw.arg}"].add(path)
            elif isinstance(n, ast.Constant) and isinstance(n.value, str):
                if n.value.startswith("--"):
                    files[n.value.partition("=")[0]].add(path)
    return files


def args(node):
    a = node.args
    fields = [
        p.arg
        for p in (*a.posonlyargs, *a.args, *a.kwonlyargs)
        if p.arg not in ("self", "cls")
    ]
    if a.vararg:
        fields.append("*" + a.vararg.arg)
    if a.kwarg:
        fields.append("**" + a.kwarg.arg)
    return fields


def keyword_args(node):
    """String keys read by name behind a public **kwargs parameter."""
    if not node.args.kwarg:
        return
    key = node.args.kwarg.arg
    seen = set()
    for n in ast.walk(node):
        if (
            isinstance(n, ast.Subscript)
            and isinstance(n.ctx, ast.Load)
            and ast.unparse(n.value) == key
        ):
            name = n.slice
        elif (
            isinstance(n, ast.Call)
            and n.args
            and ast.unparse(n.func) in (key + ".get", key + ".pop")
        ):
            name = n.args[0]
        else:
            continue
        if (
            isinstance(name, ast.Constant)
            and isinstance(name.value, str)
            and name.value not in seen
        ):
            seen.add(name.value)
            yield name.value, name.lineno


def methods(tree, owner=""):
    for n in tree.body:
        if isinstance(n, ast.ClassDef):
            yield n, owner
            yield from methods(n, n.name)
        elif isinstance(n, FUNCTIONS):
            yield n, owner


def mode(path, owner):
    if "mcp_servers" in path:
        return "MCP"
    if (
        "cdp_driver/" in path
        or "sb_cdp.py" in path
        or owner in ("cdp", "element")
    ):
        return "CDP"
    if "undetected/" in path:
        return "UC"
    if owner in PRIMARY or owner in ("driver", "driver.js", "driver.page"):
        return "WebDriver 확장" if owner != "BaseCase" else "BaseCase/SB"
    return Path(path).stem


def scan(all_features):
    rows, unknown = [], set()
    examples = calls()
    stats = Counter()
    stats["예제 Python 파일"] = len(tracked("examples/*.py"))

    def emit(k, kind, api, line, surface, params="", target="", ref=None):
        keys = k if isinstance(k, tuple) else (k,)
        if kind in ("키워드 인수", "실행 인수"):
            ref = ".".join(api.split(".")[-2:])
        elif kind == "실행 옵션":
            ref = api
        files = sorted(examples[ref]) if ref else []
        row = [
            " ".join(number(i) for i in keys),
            kind,
            surface,
            api,
            params,
            target,
            f"{path}:{line}",
            len(files),
            " ".join(files),
        ]
        rows.append(row)
        for i in keys:
            all_features[i].rows.append(row)

    def action(name, owner, strict=False):
        if name == "get" and owner == "BaseCase":
            return (301, 401)
        if name in ("get", "default_get"):
            return 301
        if name.startswith("uc_"):
            return 1501
        if name.startswith(("deferred_", "delayed_")):
            return 1703
        if name.startswith("assert_") and (
            "pdf" in name or "download" in name
        ):
            return 1203 if "pdf" in name else 1201
        if name.startswith("jquery_") and "confirm" in name:
            return 2304
        for key, f in all_features.items():
            if f.pattern and f.pattern.fullmatch(name):
                return key
        if strict:
            unknown.add((owner, name))
        return module

    def option(name):
        normalized = name.lstrip("-").replace("-", "_").lower()
        if normalized == "interval":
            return (2301, 2303)
        if normalized not in OPTIONS:
            unknown.add(("option", name))
        return OPTIONS.get(normalized, 2503)

    for path in tracked(
        "seleniumbase/*.py", "sbase/*.py", "mcp_servers/*.py", "setup.py"
    ):
        stats["분석 Python 파일"] += 1
        tree = parse(path)
        stem = Path(path).stem
        flags = set()
        module = next(
            (
                MODULES[p]
                for p in (stem, *reversed(Path(path).parts[:-1]))
                if p in MODULES
            ),
            2505,
        )
        for n, owner in methods(tree):
            name = n.name
            is_cls = isinstance(n, ast.ClassDef)
            api = f"{owner}.{name}" if owner else name
            kind = "클래스" if is_cls else "메서드" if owner else "함수"
            scope = mode(path, owner)
            params = "" if is_cls else ", ".join(args(n))
            target = ""
            if name.startswith("_"):
                if name == "__init__" and not owner.startswith("_"):
                    kind = "생성자"
                elif owner == "BaseCase" and name in (
                    "_check_browser",
                    "_print",
                ):
                    kind = "문서화된 내부 API"
                elif owner == "BaseCase" and "shadow" in name:
                    kind = "내부 동작"
                elif owner == "BaseCase" and name in (
                    "__recalculate_selector",
                    "__get_new_timeout",
                    "__check_scope",
                    "__is_cdp_swap_needed",
                ):
                    kind = "내부 동작"
                else:
                    continue
            if owner in PRIMARY:
                if kind == "생성자":
                    k = 1403 if owner == "CDPMethods" else 101
                elif kind == "문서화된 내부 API":
                    k = 104 if name == "_check_browser" else 2501
                elif kind == "내부 동작":
                    k = {
                        "__recalculate_selector": 401,
                        "__check_scope": 101,
                        "__get_new_timeout": 701,
                        "__is_cdp_swap_needed": 1401,
                    }.get(name, 404)
                else:
                    k = action(name, owner, True)
            elif stem == "server" and any(
                isinstance(d, ast.Call) and ast.unparse(d.func) == "mcp.tool"
                for d in n.decorator_list
            ):
                kind, api, k = "MCP 도구", "mcp." + name, 2401
            elif (
                name
                in (
                    "SB",
                    "Driver",
                    "DriverContext",
                    "get_driver",
                    "BaseCase",
                    "DriverMethods",
                )
                or owner == "DriverContext"
            ):
                k = 101
            elif stem in (
                "page_actions",
                "page_utils",
                "js_utils",
                "browser_launcher",
                "shared_utils",
                "decorators",
            ):
                k = HELPERS.get(name, action(name, owner))
                if k == module:
                    k = next(
                        (v for s, v in HELPER_PATTERNS.items() if s in name), k
                    )
            else:
                k = module
            if not is_cls:
                body = [
                    b
                    for b in n.body
                    if not isinstance(b, ast.Expr)
                    or not isinstance(b.value, ast.Constant)
                ]
                if len(body) == 1 and isinstance(
                    body[0], (ast.Expr, ast.Return)
                ):
                    value = body[0].value
                    if isinstance(value, ast.Call):
                        target = ast.unparse(value.func)
                if owner in PRIMARY:
                    same = re.match(
                        r"Same as (?:self\.)?(\w+)\(",
                        ast.get_docstring(n) or "",
                        re.I,
                    )
                    if same:
                        target = "self." + same[1]
            emit(k, kind, api, n.lineno, scope, params, target, name)
            if not is_cls:
                for field, line in keyword_args(n):
                    key, prefix = k, api
                    if stem in ("cdp_util", "browser", "sb_cdp"):
                        if stem == "cdp_util":
                            prefix = "cdp_util." + name
                        key = {
                            "geoloc": 1602,
                            "tzone": 1602,
                            "geolocation": 1602,
                            "timezone": 1602,
                            "platform": 1601,
                            "plat": 1601,
                            "lang": 205,
                            "downloads_path": 1201,
                        }.get(field, OPTIONS.get(field, k))
                    elif name == "get_new_driver":
                        key = option(field)
                    emit(key, "키워드 인수", prefix + "." + field, line, scope)
            if stem == "steps" and not is_cls:
                for d in n.decorator_list:
                    if (
                        isinstance(d, ast.Call)
                        and ast.unparse(d.func) == "step"
                    ):
                        emit(
                            2002,
                            "BDD 문장",
                            ast.literal_eval(d.args[0]),
                            d.lineno,
                            "behave",
                            target=name,
                        )
            if stem == "cdp_util" and name == "start":
                for arg in (*n.args.args, *n.args.kwonlyargs):
                    key = {
                        "geoloc": 1602,
                        "tzone": 1602,
                        "lang": 205,
                        "port": 1403,
                        "expert": 404,
                    }.get(arg.arg, OPTIONS.get(arg.arg, 1403))
                    emit(
                        key,
                        "실행 인수",
                        "cdp_util.start." + arg.arg,
                        arg.lineno,
                        scope,
                    )
            if (
                name in ("SB", "Driver", "get_driver", "get_new_driver")
                and not is_cls
            ):
                for field in params.split(", "):
                    if field and not field.startswith("*"):
                        emit(
                            option(field),
                            "실행 인수",
                            f"{api}.{field}",
                            n.lineno,
                            scope,
                        )

        for n in ast.walk(tree):
            if (
                stem == "behave_sb"
                and isinstance(n, ast.Compare)
                and ast.unparse(n.left) == "low_key"
            ):
                for val in ast.walk(n):
                    if isinstance(val, ast.Constant) and isinstance(
                        val.value, str
                    ):
                        emit(
                            option(val.value),
                            "Behave 옵션",
                            "-D " + val.value,
                            val.lineno,
                            "behave",
                        )
                    if (
                        isinstance(val, ast.Name)
                        and val.id == "valid_browsers"
                    ):
                        emit(
                            103,
                            "Behave 옵션",
                            "-D BROWSER",
                            val.lineno,
                            "behave",
                        )
            if stem in ("sb_manager", "driver_manager") or (
                "/console_scripts/" in path and stem.startswith("sb_")
            ):
                if isinstance(n, ast.Constant) and isinstance(n.value, str):
                    flag = n.value.rstrip("=")
                    if re.fullmatch(r"--?[\w-]+", flag) and flag not in flags:
                        flags.add(flag)
                        if stem.endswith("_manager") and flag.startswith("--"):
                            emit(
                                option(flag),
                                "스크립트 옵션 참조",
                                flag,
                                n.lineno,
                                stem,
                            )
                        elif stem.startswith("sb_") and stem != "sb_manager":
                            emit(
                                module,
                                "하위 명령 옵션 참조",
                                flag,
                                n.lineno,
                                stem,
                            )
            if isinstance(n, ast.Assign):
                for dest in n.targets:
                    lhs = ast.unparse(dest)
                    if stem == "settings" and lhs.isupper():
                        emit(option(lhs), "설정", lhs, n.lineno, "settings")
                    if not isinstance(
                        dest, ast.Attribute
                    ) or dest.attr.startswith("_"):
                        continue
                    owner = ast.unparse(dest.value)
                    rhs = n.value
                    if (
                        stem == "base_case"
                        and lhs == "self.driver"
                        and isinstance(rhs, ast.Name)
                    ):
                        emit(
                            105,
                            "드라이버 접근",
                            "BaseCase.driver",
                            n.lineno,
                            "BaseCase/SB",
                            target=rhs.id,
                        )
                    if stem == "browser_launcher" and owner in (
                        "driver",
                        "page",
                        "js",
                        "cdp",
                    ):
                        if owner in ("page", "js"):
                            owner = "driver." + owner
                    elif (
                        stem == "base_case"
                        and owner == "self"
                        and isinstance(rhs, ast.Attribute)
                        and ast.unparse(rhs.value) == "new_driver"
                    ):
                        owner = "BaseCase"
                    elif stem == "sb_cdp" and owner == "element":
                        pass
                    else:
                        continue
                    if isinstance(rhs, ast.Lambda):
                        target = (
                            ast.unparse(rhs.body.func)
                            if isinstance(rhs.body, ast.Call)
                            else "lambda"
                        )
                    elif isinstance(rhs, ast.Attribute):
                        target = ast.unparse(rhs)
                    else:
                        continue
                    k = action(dest.attr, owner, True)
                    if target.startswith("uc_"):
                        k = 1501
                    scope = (
                        "UC"
                        if dest.attr.startswith("uc_")
                        else mode(path, owner)
                    )
                    emit(
                        k,
                        "동적 연결",
                        owner + "." + dest.attr,
                        n.lineno,
                        scope,
                        ", ".join(args(rhs))
                        if isinstance(rhs, ast.Lambda)
                        else "",
                        target,
                        dest.attr,
                    )
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") in (
                "addoption",
                "add_option",
            ):
                names = [
                    a.value for a in n.args if isinstance(a, ast.Constant)
                ]
                if not names:
                    raise ValueError((path, n.lineno))
                stats[stem + " 등록"] += 1
                k = option(names[0])
                for flag in names:
                    emit(k, "실행 옵션", flag, n.lineno, stem, target=names[0])
            if (
                stem == "run"
                and isinstance(n, ast.Compare)
                and ast.unparse(n.left) == "command"
            ):
                for v in n.comparators:
                    if isinstance(v, ast.Constant) and isinstance(
                        v.value, str
                    ):
                        emit(
                            COMMANDS[v.value.lstrip("-")],
                            "CLI",
                            "sbase " + v.value,
                            n.lineno,
                            "sbase / seleniumbase",
                        )
            if (
                stem == "setup"
                and isinstance(n, ast.keyword)
                and n.arg == "entry_points"
            ):
                for group, values in ast.literal_eval(n.value).items():
                    for v in values:
                        label, dest = v.split(" = ")
                        k = (
                            2401
                            if "mcp" in label
                            else 2502
                            if group == "console_scripts"
                            else 2001
                        )
                        emit(k, "진입점", label, n.lineno, group, target=dest)
            if (
                path in ("seleniumbase/__init__.py", "sbase/__init__.py")
                and isinstance(n, ast.ImportFrom)
                and (n.module or "").startswith("seleniumbase")
            ):
                for a in n.names:
                    key = MODULES.get(
                        n.module.split(".")[-1], MODULES.get(a.name, 2505)
                    )
                    if a.name in (
                        "BaseCase",
                        "SB",
                        "Driver",
                        "DriverContext",
                        "get_driver",
                    ):
                        key = 101
                    if a.name == "MasterQA":
                        key = 2003
                    if a.name in ("sb_cdp", "cdp_driver"):
                        key = 1403
                    emit(
                        key,
                        "재노출",
                        a.asname or a.name,
                        n.lineno,
                        path.split("/")[0],
                        target=n.module + "." + a.name,
                    )
    for path in tracked(
        "integrations/*",
        ".github/workflows/*",
        "Dockerfile",
        "azure-pipelines.yml",
        "examples/cdp_mode/playwright/*.py",
    ):
        if Path(path).name == "__init__.py":
            continue
        k = (
            2402
            if "playwright/" in path
            else 2002
            if "integrations/behave/" in path
            else 2404
        )
        emit(k, "연동 예제", Path(path).name, 1, path.split("/")[0])
    if unknown:
        raise ValueError(sorted(unknown))
    aliases(rows, stats)
    return sorted(rows, key=lambda r: (r[0], r[1], r[3], r[6])), stats


def aliases(rows, stats):
    """Collapse only documented aliases within the same API and capability."""
    methods = {
        r[3]: r
        for r in rows
        if r[1] == "메서드" and r[3].split(".")[0] in PRIMARY
    }
    link = {}
    for api, row in methods.items():
        owner, name = api.split(".")
        # These wrappers change a default, restrict input or select a target.
        if name in {
            "set_content",
            "click_xpath",
            "hover_and_js_click",
            "internalize_links",
            "js_click_all",
            "switch_to_default_window",
            "switch_to_newest_window",
            "switch_to_default_tab",
            "switch_to_newest_tab",
        }:
            continue
        if row[5].startswith("self."):
            dest = row[5].replace("self.", owner + ".", 1)
            if dest in methods and row[0] == methods[dest][0]:
                link[api] = dest
    for row in rows:
        canonical = ""
        if row[3] in methods and row[1] == "메서드":
            canonical = row[3]
        elif row[1] == "동적 연결" and row[5].startswith(("DM.", "CDPM.")):
            canonical = (
                row[5]
                .replace("CDPM.", "CDPMethods.")
                .replace("DM.", "DriverMethods.")
            )
        seen = set()
        while canonical in link:
            if canonical in seen:
                canonical = min(
                    seen,
                    key=lambda api: (
                        not api.endswith(".assert_element_visible"),
                        api,
                    ),
                )
                break
            seen.add(canonical)
            canonical = link[canonical]
        row.append(canonical)
    stats["원본 메서드"] = len(methods)
    stats["대표 메서드"] = len({r[-1] for r in methods.values()})
