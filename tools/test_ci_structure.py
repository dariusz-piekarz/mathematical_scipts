import copy
import json
import unittest
from classify_ci_structure import GROUPS, classify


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
        self.assertEqual(self.run_case(), {"alg": [], "at": []})

    def test_append_alg(self):
        self.append()
        self.assertEqual(self.run_case(), {"alg": [], "at": []})

    def test_append_at(self):
        self.append("at")
        self.assertEqual(self.run_case(), {"alg": [], "at": []})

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
        self.removed.add(self.old["books"][-1]["chapters"][0])
        self.assertTrue(self.run_case()["at"])

    def test_catalog_only_append(self):
        self.append()
        self.next_drivers = self.drivers.copy()
        self.assertTrue(self.run_case()["alg"])

    def test_other_book(self):
        self.new["books"].append(dict(id="other",entrypoint="books/pl/other.tex",chapters=[]))
        self.assertEqual(self.run_case(), {"alg": [], "at": []})

    def test_catalog_schema(self):
        self.new["schema_version"] = 2
        self.assertTrue(all(self.run_case().values()))

    def test_book_removed(self):
        self.new["books"].pop()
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
        self.new["books"].append(dict(id="other",entrypoint="books/pl/other.tex",
                                      chapters=[self.old["books"][0]["chapters"][0]]))
        self.assertTrue(self.run_case()["alg"])

    def test_malformed_catalog(self):
        with self.assertRaises((ValueError,TypeError)):
            classify("{", "{}", self.drivers.get, self.next_drivers.get, set(), set())


if __name__ == "__main__":
    unittest.main()
