"""Regression checks for the inventory, run from the repository root."""

import csv
import unittest
from pathlib import Path

from generate import BOUNDARIES, checklist, features, read_review

DOCS = Path(__file__).resolve().parents[2] / "docs/porting"


def read(name):
    path = DOCS / name
    assert path.read_bytes().startswith(b"\xef\xbb\xbf")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


class InventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read("02-api-inventory.csv")
        cls.features = {r["ID"]: r for r in read("04-feature-evaluation.csv")}

    def test_surfaces(self):
        by_name = {r["API"]: r["ID"] for r in self.rows}
        for prefix, count in [
            ("BaseCase.", 454),
            ("DriverMethods.", 81),
            ("CDPMethods.", 217),
        ]:
            self.assertEqual(
                sum(
                    r["API"].startswith(prefix) and r["종류"] == "메서드"
                    for r in self.rows
                ),
                count,
            )
        for a, b in (
            ("BaseCase.goto", "BaseCase.open"),
            ("BaseCase.fill", "BaseCase.type"),
            ("cdp.locator", "cdp.find"),
            ("driver.page.click", "BaseCase.click"),
        ):
            self.assertEqual(by_name[a], by_name[b])
        self.assertNotEqual(
            by_name["BaseCase.type"], by_name["BaseCase.send_keys"]
        )
        self.assertEqual(len(by_name["BaseCase.get"].split()), 2)
        for key in [
            "driver.uc_open",
            "BaseCase.uc_click",
            "element.flash",
            "SB.headless",
            "Driver.proxy",
            "PAGE_LOAD_TIMEOUT",
            "sbase recorder",
            "mcp.start_browser",
            "--browser",
        ]:
            self.assertIn(key, by_name)

    def test_scope(self):
        ids = {i for row in self.rows for i in row["ID"].split()}
        self.assertEqual(ids, set(self.features))
        checklist = (DOCS / "05-core-checklist.md").read_text()
        for key, row in self.features.items():
            self.assertIn(f"[{key}]", checklist)
            for dep in row["필수 의존"].split():
                self.assertIn(dep, self.features)
                if row["등급"] == "P0":
                    self.assertEqual(self.features[dep]["등급"], "P0")
            score = sum(
                int(row[k]) * w
                for k, w in zip(
                    ["필수성", "시나리오", "기반성", "추가 가치", "용이성"],
                    (6, 5, 4, 3, 2),
                )
            )
            self.assertEqual(score, int(row["점수"]))

    def test_indirect_options(self):
        lookup = {row["API"]: row["ID"] for row in self.rows}
        self.assertEqual(lookup["--interval"], "23-001 23-003")
        self.assertEqual(lookup["cdp_util.start.geolocation"], "16-002")
        self.assertEqual(lookup["cdp_util.start.downloads_path"], "12-001")
        self.assertEqual(lookup["cdp_driver"], "14-003")

    def test_chrome_library_priorities(self):
        items = features()
        core = {key for key, f in items.items() if f.rank == "P0"}
        self.assertTrue({1401, 1402, 1403, 1501, 104, 1302} <= core)
        self.assertTrue({402, 602, 703, 804, 1101} <= core)
        self.assertEqual(core, set(BOUNDARIES))
        for key in (103, 1701, 2001, 2201, 2401, 2502):
            self.assertEqual(items[key].rank, "P3")

    def test_pure_cdp_independent_of_uc(self):
        items = features()

        def dependencies(key):
            keys = set(items[key].deps)
            for dep in items[key].deps:
                keys.update(dependencies(dep))
            return keys

        self.assertNotIn(1501, dependencies(1403))
        self.assertTrue({1501, 1402} <= dependencies(1401))
        self.assertIn(1402, dependencies(1403))
        self.assertIn(1402, dependencies(1302))

    def test_review(self):
        items = features()
        read_review(items, "")
        items[2002].choice = "P0"
        items[2002].memo = "업무 검토"
        marked = checklist(items.values()).replace(
            "| [20-002]", "  | [20-002]"
        )
        read_review(items, marked)
        self.assertEqual(items[2002].memo, "업무 검토")
        self.assertEqual(items[2001].final, "P0")
        items[2001].choice = "P3"
        with self.assertRaises(ValueError):
            read_review(items, checklist(items.values()))

    def test_invalid_review(self):
        items = features()
        read_review(items, "")
        text = checklist(items.values())
        for bad in (
            text.replace("[01-005]", "bad"),
            text.replace("[ ] | [ ]", "[x] | [x]", 1),
        ):
            with self.assertRaises(ValueError):
                read_review(items, bad)

    def test_aliases_and_options(self):
        by_name = {row["API"]: row["대표 메서드"] for row in self.rows}
        self.assertEqual(by_name["BaseCase.type"], "BaseCase.update_text")
        self.assertNotEqual(
            by_name["BaseCase.set_content"],
            by_name["BaseCase.load_html_string"],
        )
        self.assertEqual(
            len(
                {
                    row["원본 경로와 줄"]
                    for row in self.rows
                    if row["종류"] == "실행 옵션"
                    and row["노출 위치"] == "pytest_plugin"
                }
            ),
            125,
        )


if __name__ == "__main__":
    unittest.main()
