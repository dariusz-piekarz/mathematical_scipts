import copy
import json
import unittest
from pathlib import Path
import subprocess
import tempfile
from classify_ci_structure import GROUPS, classify, inspect


class StructureTests(unittest.TestCase):
    def setUp(self):
        self.old = {"schema_version": 1, "books": []}
        self.drivers = {}
        for group, ids in GROUPS.items():
            for i, key in enumerate(ids):
                path = f"books/pl/{key}.tex"
                chapter = f"chapters/pl/{ids[0]}/{i+1:02d}-old.tex"
                self.old["books"].append(dict(id=key, entrypoint=path, chapters=[chapter]))
                self.drivers[path] = "\\documentclass{report}\n\\begin{document}\n"+self.input(chapter)+"\\end{document}\n"
        self.new = copy.deepcopy(self.old)
        self.next_drivers = self.drivers.copy()
        self.added = set()
        self.removed = set()

    def input(self, path):
        return "\\input{../../"+path+"}\n"

    def run_case(self):
        return classify(json.dumps(self.old), json.dumps(self.new), self.drivers.get,
                        self.next_drivers.get, self.added, self.removed)

    def append(self, group="alg"):
        key = GROUPS[group][-1]
        book = next(b for b in self.new["books"] if b["id"] == key)
        p = f"chapters/pl/{GROUPS[group][0]}/90-new.tex"
        book["chapters"].append(p)
        d = book["entrypoint"]
        self.next_drivers[d] = self.next_drivers[d].replace("\\end{document}",self.input(p)+"\\end{document}")
        self.added.add(p)
        return p

    def test_unchanged(self):
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_append_alg(self):
        self.append()
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_append_at(self):
        self.append("at")
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_az1_structural_routing(self):
        self.assertEqual(GROUPS["az1"], ("complex_analysis_i",))
        self.append("az1")
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})
        path = "books/pl/complex_analysis_i.tex"
        self.next_drivers[path] = self.next_drivers[path].replace("report", "book")
        self.assertEqual({group for group, reasons in self.run_case().items() if reasons}, {"az1"})

    def test_append_existing_source(self):
        self.append()
        self.added.clear()
        self.assertTrue(self.run_case()["alg"])

    def test_preamble(self):
        self.next_drivers["books/pl/algebraic_topology.tex"] += "% changed\n"
        self.assertTrue(self.run_case()["at"])
        self.assertFalse(self.run_case()["alg"])

    def test_append_plus_macro_change(self):
        self.append()
        p = "books/pl/algebraic_geometry_volume_iii.tex"
        self.next_drivers[p] = self.next_drivers[p].replace("report","book")
        self.assertTrue(self.run_case()["alg"])

    def test_reorder(self):
        self.append()
        self.new["books"][2]["chapters"].reverse()
        self.assertTrue(self.run_case()["alg"])

    def test_remove(self):
        self.removed.add(next(b for b in self.old["books"] if b["id"] == "algebraic_topology")["chapters"][0])
        self.assertTrue(self.run_case()["at"])

    def test_catalog_only_append(self):
        self.append()
        self.next_drivers = self.drivers.copy()
        self.assertTrue(self.run_case()["alg"])

    def test_unregistered_book_fails_closed(self):
        self.new["books"].append(dict(id="other",entrypoint="books/pl/other.tex",chapters=[]))
        with self.assertRaisesRegex(ValueError, "Unregistered CI book routing"):
            self.run_case()

    def test_catalog_schema(self):
        self.new["schema_version"] = 2
        self.assertTrue(all(self.run_case().values()))

    def test_book_removed(self):
        self.new["books"] = [b for b in self.new["books"] if b["id"] != "algebraic_topology"]
        self.assertTrue(self.run_case()["at"])

    def test_append_wrong_location(self):
        p = self.append()
        d = "books/pl/algebraic_geometry_volume_iii.tex"
        self.next_drivers[d] = self.input(p) + self.drivers[d]
        self.assertTrue(self.run_case()["alg"])

    def test_append_after_end(self):
        p = self.append()
        d = "books/pl/algebraic_geometry_volume_iii.tex"
        self.next_drivers[d] = self.drivers[d] + self.input(p)
        self.assertTrue(self.run_case()["alg"])

    def test_cross_book_ownership(self):
        target = next(b for b in self.new["books"] if b["id"] == "algebraic_topology")
        target["chapters"].append(self.old["books"][0]["chapters"][0])
        self.assertTrue(self.run_case()["alg"])

    def test_append_dt_fa(self):
        for group in ("dt", "fa"):
            self.append(group)
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_append_me_pde(self):
        for group in ("me", "pde"):
            self.append(group)
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_me_pde_preamble_changes(self):
        for group in ("me", "pde"):
            path = f"books/pl/{GROUPS[group][0]}.tex"
            self.next_drivers[path] = self.drivers[path].replace("report", "book")
        result = self.run_case()
        self.assertEqual({group for group, reasons in result.items() if reasons}, {"me", "pde"})

    def test_append_gmt_ha(self):
        for group in ("gmt", "ha"):
            self.append(group)
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_gmt_ha_preamble_changes(self):
        for group in ("gmt", "ha"):
            path = f"books/pl/{GROUPS[group][0]}.tex"
            self.next_drivers[path] = self.drivers[path].replace("report", "book")
        result = self.run_case()
        self.assertEqual({group for group, reasons in result.items() if reasons}, {"gmt", "ha"})

    def test_append_algebra_books(self):
        for group in ("aa", "ap", "tg", "tr", "lie", "da"):
            self.append(group)
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_algebra_preamble_changes(self):
        for group in ("aa", "ap", "tg", "tr", "lie", "da"):
            path = f"books/pl/{GROUPS[group][0]}.tex"
            self.next_drivers[path] = self.drivers[path].replace("report", "book")
        self.assertEqual({group for group, reasons in self.run_case().items() if reasons},
                         {"aa", "ap", "tg", "tr", "lie", "da"})

    def test_new_ap_book_requires_structural_acceptance(self):
        self.old["books"] = [b for b in self.old["books"] if b["id"] != "commutative_algebra"]
        self.assertTrue(self.run_case()["ap"])
        self.assertFalse(any(reasons for group, reasons in self.run_case().items() if group != "ap"))

    def test_append_main_books(self):
        for group in ("am1", "am2", "al", "ts", "to", "lst", "mt", "mmt", "ncl"):
            self.append(group)
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_main_books_preamble_changes(self):
        groups = {"am1", "am2", "al", "ts", "to", "lst", "mt", "mmt", "ncl"}
        for group in groups:
            path = f"books/pl/{GROUPS[group][0]}.tex"
            self.next_drivers[path] = self.drivers[path].replace("report", "book")
        self.assertEqual({group for group, reasons in self.run_case().items() if reasons}, groups)

    def test_append_additional_books(self):
        for group in ("rtpc", "frac", "fsg", "op", "cat", "rp1", "rp2", "rp3", "rp4", "gw"):
            self.append(group)
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})

    def test_additional_books_preamble_changes(self):
        groups = {"rtpc", "frac", "fsg", "op", "cat", "rp1", "rp2", "rp3", "rp4", "gw"}
        for group in groups:
            path = f"books/pl/{GROUPS[group][0]}.tex"
            self.next_drivers[path] = self.drivers[path].replace("report", "book")
        self.assertEqual({group for group, reasons in self.run_case().items() if reasons}, groups)

    def test_dg_structural_routing(self):
        self.append("dg")
        self.assertEqual(self.run_case(), {group: [] for group in GROUPS})
        path = "books/pl/differential_geometry_and_topology.tex"
        self.next_drivers[path] = self.next_drivers[path].replace("report", "book")
        self.assertEqual({group for group, reasons in self.run_case().items() if reasons}, {"dg"})

    def test_dt_counter_change_is_conservative(self):
        self.append("dt")
        path = "books/pl/distribution_theory.tex"
        self.next_drivers[path] = self.next_drivers[path].replace("\\end{document}", "\\setcounter{section}{42}\n\\end{document}")
        self.assertTrue(self.run_case()["dt"])

    def test_actual_git_diff_and_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.STDOUT).decode().strip()
            def write(path, content):
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")
            def commit():
                git("add", "-A")
                git("commit", "-qm", "fixture")
                return git("rev-parse", "HEAD")
            git("init", "-q")
            git("config", "user.name", "CI fixture")
            git("config", "user.email", "ci@example.invalid")
            write("catalog/books.json", json.dumps(self.old))
            for path, body in self.drivers.items():
                write(path, body)
            for book in self.old["books"]:
                for path in book["chapters"]:
                    write(path, "old")
            before = commit()
            write(self.old["books"][0]["chapters"][0], "ordinary change")
            ordinary = commit()
            self.assertEqual(inspect(root, before, ordinary), {group: [] for group in GROUPS})
            new_path = self.append("fa")
            write(new_path, "new")
            write("catalog/books.json", json.dumps(self.new))
            write("books/pl/functional_analysis.tex", self.next_drivers["books/pl/functional_analysis.tex"])
            append = commit()
            self.assertEqual(inspect(root, ordinary, append), {group: [] for group in GROUPS})
            write("books/pl/functional_analysis.tex", self.next_drivers["books/pl/functional_analysis.tex"].replace("report", "book"))
            structural = commit()
            result = inspect(root, append, structural)
            self.assertTrue(result["fa"])
            self.assertFalse(any(result[g] for g in GROUPS if g != "fa"))

    def test_live_catalog_coverage(self):
        root = Path(__file__).resolve().parents[1]
        catalog = json.loads((root / "catalog/books.json").read_text(encoding="utf-8"))
        registered = [book for ids in GROUPS.values() for book in ids]
        self.assertEqual(len(registered), len(set(registered)))
        self.assertEqual(set(registered), {book["id"] for book in catalog["books"]})
        for book in catalog["books"]:
            self.assertTrue((root / book["entrypoint"]).is_file(), book["id"])

    def test_malformed_catalog(self):
        with self.assertRaises((ValueError,TypeError)):
            classify("{", "{}", self.drivers.get, self.next_drivers.get, set(), set())


if __name__ == "__main__":
    unittest.main()
