"""Regression tests for the curated AP migrations."""
from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.generator import MODULE_ID, PROJECT_TEMPLATE_KEYS
from backend.label_registry import Owner, resolve
from backend.latex_parser import parse_document, read_curated_aliases

ROOT = Path(__file__).resolve().parents[2]


class CommutativeAlgebraMigrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        config = ROOT / "application/config/ALIASY_PO_SCALENIACH.json"
        cls.aliases = read_curated_aliases(config)
        cls.proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-12-AP-01-04-alias-proposal-11.json").read_text(encoding="utf-8"))
        cls.ap07_proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-12-AP-07-alias-proposal-07.json").read_text(encoding="utf-8"))
        cls.ap08_proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-13-AP-08-alias-proposal-06.json").read_text(encoding="utf-8"))
        cls.ap09_proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-13-AP-09-alias-proposal-05.json").read_text(encoding="utf-8"))
        cls.ap10_proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-13-AP-10-alias-and-source-proposal-07.json").read_text(encoding="utf-8"))
        book = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        cls.ap = next(b for b in book["books"] if b["id"] == "commutative_algebra")
        source_dirs = ("commutative_algebra", "abstract_algebra", "algebraic_geometry", "differential_algebra")
        wanted = {r["old_document"] for r in cls.proposal["qualified_label_aliases_add"]} | {"AA-13", "AA-22", "AA-23", "AA-24", "ALG-01", "ALG-04", "ALG-12", "ALG-15", "ALG-16", "ALG-17", "ALG-18", "ALG-19", "ALG-24", "DA-19"}
        cls.owners = []
        for directory in source_dirs:
            for path in sorted((ROOT / "chapters/pl" / directory).glob("*.tex")):
                prefix = {"commutative_algebra": "AP", "abstract_algebra": "AA", "algebraic_geometry": "ALG", "differential_algebra": "DA"}[directory]
                if prefix != "AP" and prefix + "-" + path.name[:2] not in wanted:
                    continue
                doc = parse_document(path.read_text(encoding="utf-8-sig"), str(path))
                cls.owners.extend(Owner(doc.id, label.name) for label in doc.labels)

    def test_ap_identity_and_template(self):
        self.assertEqual(len(self.ap["chapters"]), 22)
        self.assertEqual(PROJECT_TEMPLATE_KEYS["AP"], "AP")
        self.assertTrue((ROOT / "application/config/preambles/AP.tex").is_file())
        for number, name in enumerate(self.ap["chapters"], 1):
            with self.subTest(path=name):
                doc = parse_document((ROOT / name).read_text(encoding="utf-8-sig"), name)
                self.assertEqual(doc.id, f"AP-{number:02d}")
                self.assertEqual(doc.domain, "algebra przemienna")
                self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))

    def test_all_historical_occurrences_have_exactly_one_target(self):
        rows = self.proposal["qualified_label_aliases_add"]
        self.assertEqual(len(rows), 93)
        self.assertEqual(len({(r["target_document"], r["target_label"]) for r in rows}), 82)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))

    def test_ap05_historical_labels(self):
        for label in ("aa:tw:noether-finite-presentation",
                      "aa:prz:noether-finite-presentation-z6"):
            old = Owner("AA-13", label)
            target = Owner("AP-05", label)
            with self.subTest(label=label):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))

    def test_da_old_and_new_source_aliases(self):
        rows = [r["after"] for r in self.proposal["label_aliases_replace"]]
        rows.extend(self.proposal["label_aliases_add"])
        self.assertEqual(len(rows), 10)
        for row in rows:
            with self.subTest(source=row["source_document"], label=row["original_label"]):
                target = Owner(row["target_document"], row["target_label"])
                self.assertEqual(self.owners.count(target), 1)
                result = resolve(row["source_document"], row["original_label"], self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
                self.assertEqual(resolve("DA-11", row["original_label"], self.owners, aliases=self.aliases).status, "missing")



    def test_ap06_historical_labels(self):
        rows = [{'old_document': 'ALG-04', 'old_label': 'tw:lokalizacja-plaska', 'target_document': 'AP-06', 'target_label': 'tw:lokalizacja-plaska'}, {'old_document': 'ALG-18', 'old_label': 'ga:thm:family-pid-flat', 'target_document': 'AP-06', 'target_label': 'ga:thm:family-pid-flat'}, {'old_document': 'ALG-18', 'old_label': 'ga:lem:family-flat-complex', 'target_document': 'AP-06', 'target_label': 'ga:lem:family-flat-complex'}, {'old_document': 'ALG-18', 'old_label': 'ga:thm:family-dual-flat', 'target_document': 'AP-06', 'target_label': 'ga:thm:family-dual-flat'}, {'old_document': 'ALG-18', 'old_label': 'ga:thm:family-higher-flat', 'target_document': 'AP-06', 'target_label': 'ga:thm:family-higher-flat'}]
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))


    def test_ap07_historical_labels_and_retained_aa24(self):
        rows = self.ap07_proposal["qualified_label_aliases_add"]
        replacements = self.ap07_proposal["qualified_label_aliases_replace"]
        self.assertEqual(len(rows), 26)
        self.assertEqual(len(replacements), 3)
        self.assertEqual(len({(r["target_document"], r["target_label"]) for r in rows}), 19)
        for row in rows + [r["after"] for r in replacements]:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        for label in self.ap07_proposal["retain_in_AA24"]:
            with self.subTest(retained_then_migrated=label):
                self.assertNotIn(Owner("AA-24", label), self.owners)
                self.assertNotIn(Owner("AP-07", label), self.owners)
                self.assertEqual(self.owners.count(Owner("AP-09", label)), 1)
        target = Owner("AP-09", "aa:prz:integral-cusp-normalization")
        result = resolve("ALG-03", "AA-40::aa:prz:integral-cusp-normalization", self.owners, aliases=self.aliases)
        self.assertEqual((result.status, result.owner), ("alias_resolved", target))

    def test_ap08_migrated_owners_and_historical_aliases(self):
        rows = self.ap08_proposal["add"]
        replacements = self.ap08_proposal["replace"]
        self.assertEqual(len(rows), 18)
        self.assertEqual(len(replacements), 1)
        self.assertEqual(len({(r["target_document"], r["target_label"]) for r in rows}), 18)
        for row in rows + [r["after"] for r in replacements]:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))

    def test_ap09_migrated_owners_and_historical_aliases(self):
        rows = self.ap09_proposal["add"]
        replacements = self.ap09_proposal["replace"]
        self.assertEqual(len(rows), 29)
        self.assertEqual(len(replacements), 2)
        for row in rows + [r["after"] for r in replacements]:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        self.assertEqual(self.owners.count(Owner("AP-16", "ga:cor:local-krull-height")), 1)

    def test_ap10_migrated_owners_and_historical_aliases(self):
        rows = self.ap10_proposal["add"]
        self.assertEqual(len(rows), 15)
        self.assertEqual(len({(r["target_document"], r["target_label"]) for r in rows}), 15)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        self.assertEqual(self.owners.count(Owner("ALG-17", "ga:sec:local-associated-primes")), 1)

    def test_ap12_migrated_da_owners_and_aliases(self):
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-13-AP-12-alias-proposal-04.json").read_text(encoding="utf-8"))
        self.assertEqual(len(proposal["qualified_label_aliases_add"]), 2)
        self.assertEqual(len(proposal["label_aliases_add"]), 2)
        for row in proposal["qualified_label_aliases_add"]:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("DA-01", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        for row in proposal["label_aliases_add"]:
            target = Owner(row["target_document"], row["target_label"])
            result = resolve(row["source_document"], row["original_label"], self.owners, aliases=self.aliases)
            self.assertEqual((result.status, result.owner), ("alias_resolved", target))


    def test_ap13_migrated_alg_owners_and_aliases(self):
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-13-AP-13-alias-proposal-04.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 10)
        self.assertEqual(len({(r["target_document"], r["target_label"]) for r in rows}), 10)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-19", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        self.assertEqual(sum(o.document_id == "ALG-16" for o in self.owners), 63)


    def test_ap14_migrated_alg_owners_and_aliases(self):
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-13-AP-14-migration-map-11.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 16)
        self.assertEqual(len({(r["target_document"], r["target_label"]) for r in rows}), 16)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-19", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        self.assertEqual(sum(o.document_id == "ALG-17" for o in self.owners), 17)
        self.assertEqual(sum(o.document_id == "ALG-18" for o in self.owners), 55)
        self.assertEqual(sum(o.document_id == "AP-14" for o in self.owners), 18)

    def test_ap15_migrated_alg_owners_aliases_and_archives(self):
        import hashlib
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-14-AP-15-alias-proposal-12.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 3)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-19", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        for document, label in (("ALG-15", "ga:lem:normal-affine-local"), ("AP-18", "ga:cor:local-regular-dvr"), ("ALG-04", "wn:krzywa-dvr")):
            self.assertEqual(self.owners.count(Owner(document, label)), 1)
        for document, count in (("ALG-04", 85), ("ALG-15", 64), ("ALG-17", 17), ("AP-15", 12)):
            self.assertEqual(sum(o.document_id == document for o in self.owners), count)
        archive = ROOT / "archive/pl/algebraic_geometry/pre-ap-15"
        for filename, expected in (
            ("04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex", "5cdf0480e2d47e7ce0b15d62f3a41a6bdc76e8e5"),
            ("15-dywizory-weila-i-cartiera-grupy-picarda.tex", "5a42d552294d3f1057a226698d576a5c1132b152"),
            ("17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex", "943ae94640f06a1a8903878f6c681a828af94297"),
        ):
            data = (archive / filename).read_bytes()
            header = ("blob " + str(len(data))).encode("ascii") + bytes([0])
            self.assertEqual(hashlib.sha1(header + data).hexdigest(), expected)


    def test_ap16_migrated_alg_owners_aliases_and_archive(self):
        import hashlib
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-14-AP-16-alias-proposal-07.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 9)
        self.assertEqual(len({(r["old_document"], r["old_label"]) for r in rows}), 9)
        self.assertEqual(len({(r["target_document"], r["target_label"]) for r in rows}), 9)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertEqual(old.document_id, "ALG-17")
                self.assertEqual(target.document_id, "AP-16")
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-19", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        section = Owner("ALG-17", "ga:sec:local-hilbert-samuel")
        self.assertEqual(self.owners.count(section), 1)
        self.assertEqual(sum(o.document_id == "ALG-17" for o in self.owners), 17)
        self.assertEqual(sum(o.document_id == "AP-16" for o in self.owners), 12)
        donor_name = "17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex"
        archive = ROOT / "archive/pl/algebraic_geometry/pre-ap-16" / donor_name
        data = archive.read_bytes()
        header = ("blob " + str(len(data))).encode("ascii") + bytes([0])
        self.assertEqual(hashlib.sha1(header + data).hexdigest(), "c4b9716fd0896836f5bb5c9699d6e0cd0444fd1d")
        alg = (ROOT / "chapters/pl/algebraic_geometry" / donor_name).read_text(encoding="utf-8-sig")
        ap09 = (ROOT / "chapters/pl/commutative_algebra/09-wymiar-krulla-wysokosc-idealow-i-wymiar-lokalny.tex").read_text(encoding="utf-8-sig")
        for row in rows:
            self.assertNotIn(r"\ref{" + row["old_label"] + "}", alg)
            self.assertNotIn(r"\atlasref{ALG-17::" + row["old_label"] + "}", ap09)
        self.assertIn(r"\atlasref{AP-16::ga:cor:local-krull-height}", ap09)
        aa16 = (ROOT / "chapters/pl/abstract_algebra/16-moduly-homomorfizmy-ciagi-dokladne-i-moduly-rzutowe.tex").read_text(encoding="utf-8-sig")
        self.assertIn(r"\atlasref{ALG-17::ga:sec:local-hilbert-samuel}", aa16)



    def test_ap17_migrated_alg_owners_aliases_and_archive(self):
        import hashlib
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-14-AP-17-alias-proposal-07.json").read_text(encoding="utf-8"))
        self.assertEqual(len(proposal["qualified_label_aliases"]), 2)
        for row in proposal["qualified_label_aliases"]:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            self.assertNotIn(old, self.owners)
            self.assertEqual(self.owners.count(target), 1)
            result = resolve("ALG-21", old.occurrence_id, self.owners, aliases=self.aliases)
            self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        self.assertEqual(self.owners.count(Owner("ALG-15", "ga:sec:normal-intersection-height-one")), 1)
        self.assertEqual(sum(o.document_id == "ALG-15" for o in self.owners), 64)
        self.assertEqual(sum(o.document_id == "AP-17" for o in self.owners), 5)
        data = (ROOT / "archive/pl/algebraic_geometry/pre-ap-17/15-dywizory-weila-i-cartiera-grupy-picarda.tex").read_bytes()
        header = ("blob " + str(len(data))).encode("ascii") + bytes([0])
        self.assertEqual(hashlib.sha1(header + data).hexdigest(), "0ce1623aa33a7bb63e9488e29d46da0f2e236118")
        self.assertEqual((ROOT / "chapters/pl/commutative_algebra/17-normalne-dziedziny-lokalizacje-wysokosci-jeden-i-moduly-ulamkowe.tex").read_bytes(), (ROOT / "drafts/pl/commutative_algebra/17-normalne-dziedziny-lokalizacje-wysokosci-jeden-i-moduly-ulamkowe.tex").read_bytes())

    def test_ap18_migrated_alg_owners_aliases_and_archives(self):
        import hashlib
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-14-AP-18-alias-proposal-08.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 17)
        self.assertEqual(len({(r["old_document"], r["old_label"]) for r in rows}), 17)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-22", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        for document, count in (("ALG-17", 17), ("ALG-18", 55), ("AP-18", 21)):
            self.assertEqual(sum(o.document_id == document for o in self.owners), count)
        for document, label in (("ALG-17", "ga:sec:local-regular-characterization"), ("ALG-17", "ga:sec:local-koszul"), ("ALG-18", "ga:sec:family-regular-immersion")):
            self.assertEqual(self.owners.count(Owner(document, label)), 1)
        for filename, expected in (
            ("17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex", "5fcd2d5a9e12bd4c097b42ed1f5f1e3559408ec6"),
            ("18-rodziny-plaskie-degeneracje-deformacje.tex", "f785df6dc9a009a467b2663c41d32151d4564cca"),
        ):
            data = (ROOT / "archive/pl/algebraic_geometry/pre-ap-18" / filename).read_bytes()
            header = ("blob " + str(len(data))).encode("ascii") + bytes([0])
            self.assertEqual(hashlib.sha1(header + data).hexdigest(), expected)
        self.assertEqual((ROOT / "chapters/pl/commutative_algebra/18-regularne-pierscienie-lokalne-i-kompleks-koszula.tex").read_bytes(), (ROOT / "drafts/pl/commutative_algebra/18-regularne-pierscienie-lokalne-i-kompleks-koszula.tex").read_bytes())


    def test_ap19_migrated_alg_owners_aliases_and_archives(self):
        import hashlib
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-14-AP-19-alias-proposal-07.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 19)
        self.assertEqual(len({(r["old_document"], r["old_label"]) for r in rows}), 19)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-19", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        for document, count in (("ALG-17", 17), ("ALG-19", 111), ("AP-19", 20)):
            self.assertEqual(sum(o.document_id == document for o in self.owners), count)
        for filename, expected in (
            ("17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex", "462b306790847eb478015f8678dfbfd74e2b6bed"),
            ("19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex", "a52b7a4d7f901b0483b58102425e273a61051390"),
        ):
            data = (ROOT / "archive/pl/algebraic_geometry/pre-ap-19" / filename).read_bytes()
            header = ("blob " + str(len(data))).encode("ascii") + bytes([0])
            self.assertEqual(hashlib.sha1(header + data).hexdigest(), expected)
        self.assertEqual((ROOT / "chapters/pl/commutative_algebra/19-glebokosc-i-moduly-cohena-macaulaya.tex").read_bytes(),
                         (ROOT / "drafts/pl/commutative_algebra/19-glebokosc-i-moduly-cohena-macaulaya.tex").read_bytes())
        donor = (ROOT / "chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex").read_text(encoding="utf-8")
        self.assertIn(r"\begin{definicja}[Schemat Cohena--Macaulaya]", donor)
        self.assertIn(r"\atlasref{AP-19::ga:def:local-cohen-macaulay}{AP-19}", donor)


    def test_ap20_migrated_alg_owners_aliases_and_archive(self):
        import hashlib
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-14-AP-20-alias-proposal-08.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 13)
        self.assertEqual(len({(r["old_document"], r["old_label"]) for r in rows}), 13)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-17", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        for document, count in (("ALG-17", 17), ("AP-20", 17)):
            self.assertEqual(sum(o.document_id == document for o in self.owners), count)
        for label in ("ga:sec:local-complete-intersections", "ga:sec:local-serre-normality",
                      "ga:cor:local-cm-normal-serre", "ga:sec:local-strict-hierarchy"):
            self.assertEqual(self.owners.count(Owner("ALG-17", label)), 1)
        data = (ROOT / "archive/pl/algebraic_geometry/pre-ap-20/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex").read_bytes()
        header = ("blob " + str(len(data))).encode("ascii") + bytes([0])
        self.assertEqual(hashlib.sha1(header + data).hexdigest(), "133a187ebac5403010f538c32c6bdd94dd751491")
        self.assertEqual((ROOT / "chapters/pl/commutative_algebra/20-przeciecia-zupelne-i-kryteria-serrea.tex").read_bytes(),
                         (ROOT / "drafts/pl/commutative_algebra/20-przeciecia-zupelne-i-kryteria-serrea.tex").read_bytes())
        donor = (ROOT / "chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex").read_text(encoding="utf-8")
        for row in rows:
            self.assertNotIn(r"\ref{" + row["old_label"] + "}", donor)
        self.assertNotIn(r"\atlasref{AP-20::ga:lem:local-ci-quadratic-bound}", donor)
        self.assertEqual(self.owners.count(Owner("AP-21", "ga:ex:local-gorenstein-not-ci")), 1)
        self.assertIn(r"\atlasref{AP-20::ga:lem:local-ci-quadratic-bound}", (ROOT / "chapters/pl/commutative_algebra/21-moduly-kanoniczne-i-pierscienie-gorensteina.tex").read_text(encoding="utf-8"))

    def test_ap21_migrated_alg_owners_aliases_and_archive(self):
        import hashlib
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-14-AP-21-alias-proposal-11.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 23)
        self.assertEqual(len({(r["old_document"], r["old_label"]) for r in rows}), 23)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-17", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        for document, count in (("ALG-17", 17), ("AP-21", 29)):
            self.assertEqual(sum(o.document_id == document for o in self.owners), count)
        for item in proposal["retained_navigation"]:
            self.assertEqual(self.owners.count(Owner(item["document"], item["label"])), 1)
        data = (ROOT / "archive/pl/algebraic_geometry/pre-ap-21/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex").read_bytes()
        header = ("blob " + str(len(data))).encode("ascii") + bytes([0])
        self.assertEqual(hashlib.sha1(header + data).hexdigest(), "e2ae47a56b210109f74776e4cfe3ce236e41db8f")
        self.assertEqual((ROOT / "chapters/pl/commutative_algebra/21-moduly-kanoniczne-i-pierscienie-gorensteina.tex").read_bytes(), (ROOT / "drafts/pl/commutative_algebra/21-moduly-kanoniczne-i-pierscienie-gorensteina.tex").read_bytes())
        donor = (ROOT / "chapters/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex").read_text(encoding="utf-8")
        for row in rows:
            self.assertNotIn(r"\ref{" + row["old_label"] + "}", donor)
        for label in proposal["remaining_local_references"]:
            self.assertIn(r"\atlasref{AP-21::" + label + "}", donor)
        self.assertIn("Dla lokalnie noetherowskiego schematu warunek Gorensteina", donor)

    def test_ap22_migrated_alg_owners_aliases_and_archives(self):
        import hashlib
        proposal = json.loads((ROOT / "audits/commutative_algebra/2026-12-15-AP-22-alias-proposal-05.json").read_text(encoding="utf-8"))
        rows = proposal["qualified_label_aliases"]
        self.assertEqual(len(rows), 2)
        self.assertEqual(len({(r["old_document"], r["old_label"]) for r in rows}), 2)
        for row in rows:
            old = Owner(row["old_document"], row["old_label"])
            target = Owner(row["target_document"], row["target_label"])
            with self.subTest(old=old.occurrence_id):
                self.assertNotIn(old, self.owners)
                self.assertEqual(self.owners.count(target), 1)
                result = resolve("ALG-22", old.occurrence_id, self.owners, aliases=self.aliases)
                self.assertEqual((result.status, result.owner), ("alias_resolved", target))
        for document, count in (("ALG-04", 85), ("ALG-12", 33), ("AP-22", 35)):
            self.assertEqual(sum(o.document_id == document for o in self.owners), count)
        for label in ("ga:def:smooth-standard", "ga:thm:smooth-flat-geometric",
                      "ga:st:smooth-base-change", "ga:st:smooth-composition",
                      "ga:sec:infinitesimal-lifting"):
            self.assertEqual(self.owners.count(Owner("ALG-12", label)), 1)
        self.assertEqual(self.owners.count(Owner("ALG-04", "sec:differentials")), 1)
        for filename, expected, old_label in (
            ("04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex", "f3c5fd51239a553f7180222746a529942f505b7a", "st:kahler"),
            ("12-morfizmy-schematow.tex", "062c3dbd9d5aa77598a51b8d9a123de907a1f272", "ga:st:jacobian-lifting"),
        ):
            data = (ROOT / "archive/pl/algebraic_geometry/pre-ap-22" / filename).read_bytes()
            header = ("blob " + str(len(data))).encode("ascii") + bytes([0])
            self.assertEqual(hashlib.sha1(header + data).hexdigest(), expected)
            donor = (ROOT / "chapters/pl/algebraic_geometry" / filename).read_text(encoding="utf-8")
            self.assertNotIn(r"\ref{" + old_label + "}", donor)
            self.assertIn(r"\atlasref{AP-22::" + old_label + "}", donor)
        filename = "22-rozniczki-kahlera-gladkosc-formalna-i-etale.tex"
        self.assertEqual((ROOT / "chapters/pl/commutative_algebra" / filename).read_bytes(),
                         (ROOT / "drafts/pl/commutative_algebra" / filename).read_bytes())

if __name__ == "__main__":
    unittest.main()
