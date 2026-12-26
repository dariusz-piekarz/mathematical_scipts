"""Testy funkcjonalne parsera i bazy. Uruchom: python -m unittest discover -s tests -v"""
from pathlib import Path
from contextlib import closing, redirect_stdout
import io
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Event
import sqlite3
from unittest.mock import patch
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.latex_parser import (
    analyze_selection, build_database, connect, graph_edges, grouped, masked_source, parse_document,
    main, search, show_label,
)


class ParserTests(unittest.TestCase):
    def test_stokes_for_manifolds_with_corners_is_indexed(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex"
        doc = parse_document(path.read_text(encoding="utf-8-sig"), str(path))
        self.assertEqual(doc.id, "AM2-40")
        target = "ma2:thm:stokes-corners"
        labels = [label for label in doc.labels if label.name == target]
        self.assertEqual(len(labels), 1)
        self.assertEqual(labels[0].entity_id, "label:" + target)
        theorems = [entity for entity in doc.entities if entity.kind == "theorem"
                    and entity.title == "Twierdzenie Stokesa dla podrozmaitości z narożami"]
        self.assertEqual(len(theorems), 1)

    def test_mathematical_analysis_i_identity_and_template(self):
        from backend.generator import MODULE_ID, PROJECT_TEMPLATE_KEYS
        doc = parse_document(r"\chapter{Liczby}", "chapters/pl/mathematical_analysis_i/01-konstrukcja-systemow-liczbowych.tex")
        self.assertEqual(doc.id, "AM1-01")
        self.assertEqual(doc.domain, "analiza matematyczna I")
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertEqual(PROJECT_TEMPLATE_KEYS["AM1"], "AM1")
        root = Path(__file__).resolve().parents[1]
        template = (root / "config/preambles/AM1.tex").read_text(encoding="utf-8")
        book = (root.parent / "books/pl/mathematical_analysis_i.tex").read_text(encoding="utf-8")
        self.assertEqual(template.strip(), book.split(r"\begin{document}", 1)[0].strip())

    def test_measure_theory_cutover_stable_document_identity(self):
        from backend.latex_parser import module_id, read_curated_aliases
        root = Path(__file__).resolve().parents[2]
        jets = root / "chapters/pl/geometric_measure_theory/09-rozniczkowalnosc-przyblizona-i-aproksymacja-whitneya.tex"
        doc = parse_document(jets.read_text(encoding="utf-8"), str(jets))
        self.assertEqual(doc.id, "GMT-09")
        self.assertEqual(module_id(jets), "GMT-09")
        aliases = read_curated_aliases(root / "application/config/ALIASY_PO_SCALENIACH.json")
        historical = {key: value for key, value in aliases.items()
                      if key[0] == "" and key[1].startswith("ME-30::")}
        self.assertEqual(len(historical), 77)
        self.assertEqual(historical[("", "ME-30::ch:dzety")],
                         ("GMT-09", "ch:dzety"))
        self.assertEqual(historical[("", "ME-30::def:RNP-30")],
                         ("RTPC-28", "def:rnp15b"))
        self.assertEqual(historical[("", "ME-30::def:birkhoff-30")],
                         ("RTPC-23", "def:birkhoff15b"))
        self.assertEqual(aliases[("", "ME-32::ch:daniell-stone-32")],
                         ("RTPC-13", "ch:daniell-stone-32"))
        self.assertFalse((jets.parent / "30-miary-wektorowe-calka-bochnera-i-wlasnosc-radona-nikodyma.tex").exists())

    def test_operator_theory_identity_and_references(self):
        from backend.generator import MODULE_ID, PROJECT_TEMPLATE_KEYS
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/01-operatory-ograniczone-sprzezenie-i-topologie.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-01")
        self.assertEqual(doc.domain, "teoria operatorów")
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertEqual(PROJECT_TEMPLATE_KEYS["OP"], "OP")
        targets = {r.target for r in doc.references}
        self.assertIn("FA-04::def:operator-topologies", targets)
        self.assertIn("FA-13::thm:adjoint13", targets)
        self.assertIn("FA-13::thm:orth-decomposition13", targets)
        self.assertIn("AM2-01::prop:operator-norm12", targets)
        self.assertIn("LA-24::def:lin21-commutant", targets)
        self.assertIn("FA-28::def:topologies-ap28", targets)

    def test_operator_theory_second_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/02-operatory-samosprzezone-normalne-dodatnie-unitarne-i-rzuty.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-02")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in ("prop:op01-reducing", "ex:op01-shifts",
                       "FA-13::thm:orth-decomposition13", "LA-14::def:lin14-normal",
                       "LA-13::thm:lin13-projection-characterization",
                       "LA-13::thm:lin13-commuting-projections"):
            self.assertIn(target, targets)

        self.assertNotIn("FA-32::def:normal32", targets)
        self.assertNotIn("FA-32::lem:spectral-permanence32", targets)

    def test_operator_theory_third_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/03-dodatni-pierwiastek-izometrie-czesciowe-i-rozklad-polarny.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-03")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in ("prop:op01-banach", "prop:op01-kernel-range",
                       "prop:op02-positive-powers", "lem:op02-positive-cs",
                       "prop:op02-projection", "thm:op03-positive-root",
                       "prop:op03-partial-character", "ex:op02-shift",
                       "OP-14::cor:op14-normal-polar", "LA-15::thm:lin15-polar"):
            self.assertIn(target, targets)

    def test_operator_theory_fourth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/04-operatory-zwarte-i-skonczonego-rzedu.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-04")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op04-compact-criteria", "thm:op04-schauder-adjoint",
            "thm:op04-tails", "FA-28::def:compact-approximable28",
            "FA-28::thm:hilbert-map28", "FA-28::thm:ap-compact-operators28",
            "FA-13::thm:riesz-hilbert13", "FA-13::thm:adjoint13",
            "OP-06::thm:op06-integral-compact", "OP-05::lem:op05-compact-eigenvalue",
            "FA-26::thm:schur-l1-26", "GT-07::thm:topog-zwartosc-sieci",
            "AA-15::aa:def:nc-ideals", "LA-07::thm:lin7-jadro-obraz-dualnego",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_fifth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/05-operatory-fredholma-indeks-i-alternatywa.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-05")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op04-ideal-compact", "thm:op04-schauder-adjoint",
            "thm:op04-hilbert-approximation", "thm:op04-ideals",
            "thm:op05-atkinson", "thm:op05-fredholm-compatibility",
            "LA-03::thm:lin3-rzad-nullity", "LA-13::thm:lin13-kernel-image",
            "FA-11::thm:open-mapping11", "RTPC-18::lem:neumann15",
            "thm:op11-riesz-schauder", "PDE-12::thm:pde12-general-fredholm",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_sixth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/06-operatory-hilberta-schmidta-i-klasy-sladowej.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-06")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "lem:op06-unordered-sums", "thm:op06-hs-basis",
            "thm:op03-positive-root", "thm:op03-polar",
            "thm:op06-hs-ideal", "thm:op06-hs-product",
            "thm:op06-trace-variation", "thm:op06-trace-linear",
            "thm:op06-integral-compact",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_seventh_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/07-operatory-nieograniczone-dziedziny-i-sprzezenie.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-07")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "prop:op07-graph", "thm:op07-closable-adjoint",
            "thm:op07-closable-sequence", "prop:op07-adjoint-order",
            "FA-11::thm:closed-graph11", "PDE-12::def:pde12-adjoint",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_eighth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/08-operatory-symetryczne-i-rozszerzenia-samosprzezone.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-08")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "lem:op08-symmetric-resolvent", "thm:op08-selfadjoint-range",
            "thm:op08-von-neumann", "prop:op07-graph",
            "prop:op07-adjoint-range", "prop:op07-bounded-perturbation",
            "thm:op07-closable-adjoint", "prop:op07-adjoint-order",
            "PDE-12::thm:pde12-A-selfadjoint",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_ninth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/09-algebry-banacha-widmo-i-promien-spektralny.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-09")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "def:op07-resolvent",
            "lem:op09-neumann",
            "thm:op09-spectral-radius",
            "AM2-07::ma2:def:normed-algebra",
            "AM2-07::ma2:thm:neumann",
            "AM2-07::ma2:thm:inverse-perturbation",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_tenth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/10-rodzaje-widma-i-widmo-istotne.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-10")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "def:op09-spectrum",
            "thm:op09-spectrum-nonempty",
            "lem:op09-neumann",
            "prop:op10-dense-range",
            "def:op05-fredholm",
            "thm:op04-ideal-compact",
            "thm:op04-identity-compact",
            "cor:op05-atkinson-quotient",
            "thm:op10-approx-properties",
            "ex:op05-shift-index",
            "cor:op10-normal-types",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_eleventh_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/11-teoria-riesza-schaudera-i-widmo-operatorow-zwartych.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-11")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "cor:op05-fredholm-banach",
            "lem:op04-riesz",
            "def:op09-spectrum",
            "def:op10-spectral-types",
            "thm:op04-ideal-compact",
            "thm:op04-identity-compact",
            "thm:op09-spectrum-nonempty",
            "thm:op11-generalized-eigenspace",
            "lem:op09-neumann",
            "thm:op10-essential-quotient",
            "prop:op04-finite-rank",
            "thm:op11-riesz-schauder",
            "ex:op04-volterra",
            "ex:op09-volterra-radius",
            "cor:op11-compact-essential",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twelfth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/12-holomorficzny-rachunek-funkcyjny-i-rzuty-riesza.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-12")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "def:op09-spectrum",
            "thm:op09-spectrum-nonempty",
            "def:op12-holomorphic-calculus",
            "lem:op09-neumann",
            "thm:op12-holomorphic-calculus",
            "thm:op11-generalized-eigenspace",
            "thm:op11-riesz-schauder",
            "cor:op11-local-resolvent",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_thirteenth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/13-ciagly-rachunek-funkcyjny-i-przemienne-cstar-algebry.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-13")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op09-spectrum-nonempty",
            "lem:op09-neumann",
            "lem:op13-gelfand-mazur",
            "thm:op09-spectral-radius",
            "thm:op12-holomorphic-calculus",
            "lem:op13-normal-radius",
            "thm:op13-gelfand-spectrum",
            "lem:op13-stone-weierstrass",
            "thm:op02-selfadjoint-norm",
            "lem:op13-spectral-permanence",
            "thm:op13-commutative-cstar",
            "thm:op13-continuous-calculus",
            "def:op12-holomorphic-calculus",
            "def:op12-riesz-projection",
            "FA-09::cor:alaoglu-norm",
            "AM2-12::ma2:thm:approx-stone-complex",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_fourteenth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/14-miary-spektralne-i-borelowski-rachunek-funkcyjny.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-14")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op13-continuous-calculus",
            "lem:op13-stone-weierstrass",
            "def:op14-pvm",
            "lem:op14-cyclic-model",
            "lem:op14-pvm-integral",
            "thm:op14-spectral-normal",
            "thm:op14-spectral-support",
            "ex:op10-multiplication-continuous",
            "thm:op03-polar",
            "cor:op13-positive-projections",
            "thm:op03-positive-root",
            "thm:op11-riesz-schauder",
            "thm:op14-borel-convergence",
            "ME-21::thm:riesz-complex-21",
            "LA-14::thm:lin14-spectral-projections",
            "ME-21::thm:riesz-positive-21",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_fifteenth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/15-twierdzenie-spektralne-dla-operatorow-nieograniczonych.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-15")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "def:op14-pvm",
            "lem:op14-pvm-integral",
            "lem:op15-unbounded-integral",
            "thm:op08-cayley",
            "thm:op14-spectral-normal",
            "cor:op14-spectral-types",
            "thm:op14-spectral-support",
            "def:op07-resolvent",
            "thm:op08-selfadjoint-range",
            "thm:op15-spectral-selfadjoint",
            "ex:op08-mult-unbounded",
            "ME-07::def:integral-positive",
            "DT-10::sec:temperowane22",
            "DT-11::thm:plancherel22",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_sixteenth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/16-kontrakcje-operatory-defektu-i-przesuniecia.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-16")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op03-positive-root",
            "cor:op14-spectral-types",
            "thm:op09-spectrum-nonempty",
            "lem:op13-stone-weierstrass",
            "thm:op13-continuous-calculus",
            "cor:op13-positive-projections",
            "thm:op16-defect-intertwining",
            "thm:op16-julia",
            "ex:op10-unilateral-shift",
            "prop:op16-defect",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_seventeenth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/17-rozklad-wolda.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-17")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "prop:op02-isometry",
            "thm:op03-positive-root",
            "def:op16-contraction",
            "lem:op17-wandering",
            "def:op16-shifts",
            "prop:op16-shift-defects",
            "thm:op17-wold",
            "cor:op17-projections",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_eighteenth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/18-minimalne-dylatacje-i-twierdzenie-sz-nagyego.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-18")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "def:op16-contraction",
            "prop:op16-defect",
            "thm:op18-isometric",
            "lem:op18-moments",
            "thm:op17-wold",
            "thm:op18-uniqueness",
            "prop:op18-necessary",
            "thm:op18-unitary-extension",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_nineteenth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/19-nierownosc-von-neumanna-i-zbiory-spektralne.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-19")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op18-sz-nagy",
            "lem:op09-neumann",
            "thm:op13-continuous-calculus",
            "thm:op19-von-neumann",
            "thm:op09-polynomial-mapping",
            "thm:op12-holomorphic-calculus",
            "thm:op19-disk-spectral",
            "prop:op19-normal-spectral",
            "lem:op19-matrix-calculus",
            "def:op19-complete",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twentieth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/20-podnoszenie-komutantu-i-modele-funkcyjne.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-20")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op03-positive-root",
            "thm:op18-isometric",
            "thm:op18-uniqueness",
            "prop:op16-defect",
            "lem:op20-one-step",
            "thm:op20-pure-model",
            "prop:op18-adjoint",
            "cor:op17-pure",
            "lem:op17-wandering",
            "thm:op17-wold",
            "cor:op17-projections",
            "thm:op16-defect-intertwining",
            "thm:op20-characteristic",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twenty_first_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-21")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op19-von-neumann",
            "lem:op21-hardy-multiplier",
            "thm:op20-general-model",
            "lem:op21-bilateral-multiplier",
            "thm:op20-lifting",
            "prop:op21-shift-commutant",
            "thm:op21-pick",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twenty_second_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/22-twierdzenie-ando-i-dylatacje-par.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-22")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op18-sz-nagy",
            "prop:op16-defect",
            "lem:op22-multipliers",
            "lem:op22-defect-unitary",
            "thm:op22-isometric-ando",
            "lem:op22-unitary-extension",
            "thm:op22-ando",
            "thm:op13-commutative-cstar",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twenty_third_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/23-kontrprzyklady-dla-trzech-kontrakcji.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-23")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op13-commutative-cstar",
            "thm:op22-matrix-ando",
            "lem:op23-triangular",
            "thm:op23-parrott",
            "lem:op23-kv-polynomial",
            "prop:op23-dilation-implies",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twenty_fourth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/24-kompleks-koszula-i-widmo-taylora.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-24")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "lem:op24-exterior",
            "lem:op24-homotopy",
            "thm:op24-dirac",
            "thm:op24-bezout",
            "thm:op24-finite-spectrum",
            "cor:op24-finite-mapping",
            "lem:op24-cone-exact",
            "thm:op09-spectrum-nonempty",
            "lem:op24-cone-inverse",
            "thm:op24-projection",
            "lem:op24-cone-homotopy",
            "cor:op24-nonempty",
            "thm:op24-power-calculus",
            "thm:op24-polydisk-mapping",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twenty_fifth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-25")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "prop:op25-kernel-properties",
            "prop:op25-multiplier-adjoint",
            "thm:op25-multiplier-criterion",
            "cor:op25-multiplier-pointwise",
            "lem:op21-hardy-multiplier",
            "thm:op21-pick",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twenty_sixth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/26-przestrzen-druryego-arvesona-i-kontrakcje-wierszowe.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-26")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op25-moore-aronszajn",
            "thm:op25-matrix-multiplier",
            "thm:op26-shift",
            "lem:op26-iterate",
            "thm:op26-poisson",
            "cor:op26-compression",
            "lem:op26-radial-multipliers",
            "thm:op26-drury",
            "thm:op26-da-space",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twenty_seventh_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/27-klasa-schura-aglera-i-interpolacja-na-polidysku.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-27")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "def:op25-positive-kernel",
            "thm:op24-power-calculus",
            "thm:op25-moore-aronszajn",
            "thm:op25-kernel-operations",
            "thm:op27-decomposition-realization",
            "thm:op27-transfer-contractivity",
            "lem:op27-cone",
            "thm:op27-finite-interpolation",
            "thm:op27-agler",
            "thm:op19-von-neumann",
            "cor:op22-ando-inequality",
            "thm:op23-kv",
            "thm:op27-matrix-interpolation",
        ):
            self.assertIn(target, targets)

    def test_operator_theory_twenty_eighth_chapter_references(self):
        root = Path(__file__).resolve().parents[2]
        path = root / "chapters/pl/operator_theory/28-nierownosci-na-kuli-i-polidysku-dla-macierzy.tex"
        doc = parse_document(path.read_text(encoding="utf-8"), str(path))
        self.assertEqual(doc.id, "OP-28")
        self.assertEqual(doc.domain, "teoria operatorów")
        targets = {r.target for r in doc.references}
        for target in (
            "thm:op26-drury",
            "ex:op26-multiplier-vs-sup",
            "def:op27-schur-agler",
            "thm:op23-kv",
            "thm:op19-von-neumann",
            "cor:op22-ando-inequality",
            "lem:op28-two-point-schwarz",
            "thm:op28-dimension-reduction",
            "thm:op28-two-by-two",
            "lem:op28-three-density",
            "thm:op26-da-space",
            "thm:op26-shift",
            "thm:op24-power-calculus",
            "ex:op28-three-point-counterexample",
        ):
            self.assertIn(target, targets)

    def test_nested_arguments(self):
        x = r"{Tytuł z {zagnieżdżeniem} oraz \textbf{tekstem}}"
        self.assertEqual(grouped(x, 0), (x[1:-1], len(x)))

    def test_comment_and_escaped_percent(self):
        txt = "tekst \\% nie komentarz \\ref{widoczny}\n% \\ref{ukryty}\n\\ref{tak}"
        masked = masked_source(txt)
        self.assertNotIn("\\ref{ukryty}", masked)
        self.assertIn("\\ref{widoczny}", masked)
        self.assertIn("\\ref{tak}", masked)
        self.assertEqual(len(masked), len(txt))
        self.assertEqual([i for i,x in enumerate(masked) if x=='\n'], [i for i,x in enumerate(txt) if x=='\n'])

    def test_verbatim_and_inline_verb(self):
        txt = "\\begin{lstlisting}\n\\ref{zly}\n\\end{lstlisting}\n\\verb|\\ref{zly2}| \\ref{dobry}"
        doc = parse_document(txt, "rozdzialy/ALG-00--test.tex")
        self.assertEqual([x.target for x in doc.references], ["dobry"])

    def test_heading_nested_reference(self):
        doc = parse_document(r"\chapter{Wstęp \ref{pojecie}}\label{ch:wstep}", "rozdzialy/TOP-01--x.tex")
        self.assertEqual([r.target for r in doc.references], ["pojecie"])
        self.assertEqual(doc.labels[0].entity_id, "label:ch:wstep")

    def test_theorem_label_is_owned(self):
        txt = ("\\chapter{X}\\label{ch:x}\n\\begin{twierdzenie}[Własność]"
               "\\label{tw:w}Niech X ...\\end{twierdzenie}\n"
               "\\begin{proof}Dowód.\\end{proof}\n")
        d = parse_document(txt, "rozdzialy/ALG-00--x.tex")
        self.assertEqual(next(l for l in d.labels if l.name=="tw:w").entity_id,
                         "label:tw:w")
        self.assertEqual(next(e for e in d.entities if e.kind=="theorem").title, "Własność")
        self.assertTrue(any(e.kind=="proof" for e in d.entities))

    def test_multi_ref_and_hyperref(self):
        d = parse_document(r"\cref{tw:x,lem:y} \eqref{eq:z} \hyperref[sec:abc]{tekst}", "rozdzialy/TOP-00--test.tex")
        self.assertEqual([r.target for r in d.references], ["tw:x", "lem:y", "eq:z", "sec:abc"])

    def test_parent_section_and_line(self):
        txt = "\\chapter{A}\n\\section{B}\n\\begin{definicja}\\label{def:b}Treść\\end{definicja}"
        d = parse_document(txt, "rozdzialy/GA-00--x.tex")
        section = next(e for e in d.entities if e.kind == "section")
        child = next(e for e in d.entities if e.kind == "definition")
        self.assertEqual(child.parent_id, section.id)
        self.assertEqual(d.labels[0].line, 3)

    def test_label_id_persists_after_new_preceding_theorem(self):
        fixed = r"\chapter{A}\begin{twierdzenie}\label{tw:stable}Zdanie\end{twierdzenie}"
        added = r"\chapter{A}\begin{twierdzenie}Nowe\end{twierdzenie}\begin{twierdzenie}\label{tw:stable}Zdanie\end{twierdzenie}"
        before = parse_document(fixed, "rozdzialy/TOP-00--test.tex")
        after = parse_document(added, "rozdzialy/TOP-00--test.tex")
        self.assertEqual(before.labels[0].entity_id, after.labels[0].entity_id)
        self.assertEqual(after.labels[0].entity_id, "label:tw:stable")

    def test_starred_heading(self):
        d = parse_document(r"\section*{Podsumowanie}", "rozdzialy/TOP-00--test.tex")
        self.assertTrue(d.entities[0].starred)


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        folder = self.root / "rozdzialy"
        folder.mkdir()
        (folder / "ALG-00--start.tex").write_text(
            "\\chapter{Algebra}\\label{ch:alg}\n\\begin{twierdzenie}"
            "\\label{tw:alg}Własność\\end{twierdzenie}", encoding="utf8")
        (folder / "TOP-00--top.tex").write_text(
            "\\chapter{Topologia}\\label{ch:top}"
            "Wykorzystujemy \\ref{tw:alg}.", encoding="utf8")
        self.path = self.root / "data" / "biblioteka.db"
        self.folder = folder

    def tearDown(self): self.tmp.cleanup()

    def test_index_and_graph(self):
        report=build_database(self.folder,self.path)
        self.assertEqual(report["documents"], 2)
        self.assertEqual(report["labels"],3)
        self.assertEqual(report["references"],1)
        self.assertEqual(report["missing_references"],0)
        self.assertEqual(report["cross_document_edges"],1)
        with closing(connect(self.path)) as c:
            self.assertEqual(graph_edges(c)[0]["source_document"], "TOP-00")
            self.assertIn("Własność", show_label(c,"tw:alg")["latex"])
            self.assertTrue(search(c,"Algebra"))

    def test_plan_external_reference(self):
        build_database(self.folder, self.path)
        with closing(connect(self.path)) as c:
            plan = analyze_selection(c,["TOP-00"])
            self.assertEqual(plan["external_references"],1)
            self.assertEqual(plan["internal_references"],0)
            self.assertEqual(plan["external_targets"][0]["module"],"ALG-00")
            self.assertEqual(plan["external_targets"][0]["labels"],["tw:alg"])

    def test_missing_ref_is_reported(self):
        (self.folder / "TOP-00--top.tex").write_text("\\ref{nieistnieje}",encoding="utf8")
        report=build_database(self.folder,self.path)
        self.assertEqual(report["missing_references"],1)
        self.assertEqual(report["missing_targets"][0]["target_label"],"nieistnieje")

    def test_duplicate_label_is_reported(self):
        (self.folder / "TOP-00--top.tex").write_text("\\label{ch:alg}",encoding="utf8")
        report=build_database(self.folder,self.path)
        self.assertEqual(report["duplicate_labels"],1)
        self.assertEqual(report["duplicate_labels_detail"][0]["label"],"ch:alg")

    def test_shared_label_lookup_requires_owner(self):
        (self.folder / "TOP-00--top.tex").write_text(
            "\\chapter{Topologia}\\label{ch:alg}", encoding="utf8")
        build_database(self.folder, self.path)
        with closing(connect(self.path)) as c:
            shared = show_label(c, "ch:alg")
            self.assertTrue(shared["ambiguous"])
            self.assertEqual([x["document_id"] for x in shared["candidates"]],
                             ["ALG-00", "TOP-00"])
            self.assertNotIn("latex", shared)
            self.assertEqual(show_label(c, "ch:alg", document_id="TOP-00")["document_id"],
                             "TOP-00")
            self.assertEqual(show_label(c, "ch:alg", document_id="ALG-00")["document_id"],
                             "ALG-00")
            self.assertIsNone(show_label(c, "ch:alg", document_id="DG-99"))
        args = ["show", "--db", str(self.path), "--label", "ch:alg"]
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(args), 2)
            self.assertIn('"ambiguous": true', out.getvalue())
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(args + ["--document", "TOP-00"]), 0)
            self.assertIn('"document_id": "TOP-00"', out.getvalue())

    def test_failed_rebuild_closes_connection_and_preserves_index(self):
        build_database(self.folder, self.path)
        before = self.path.read_bytes()
        (self.folder / "TOP-00--top.tex").write_bytes(b"\xff")
        opened = []
        real_connect = sqlite3.connect

        def track(*args, **kwargs):
            con = real_connect(*args, **kwargs)
            opened.append(con)
            return con

        with patch("backend.latex_parser.sqlite3.connect", side_effect=track):
            with self.assertRaises(UnicodeDecodeError):
                build_database(self.folder, self.path)
        self.assertEqual(len(opened), 1)
        with self.assertRaises(sqlite3.ProgrammingError):
            opened[0].execute("SELECT 1")
        self.assertEqual(list(self.path.parent.glob(f".{self.path.name}.build-*")), [])
        self.assertEqual(self.path.read_bytes(), before)
        with closing(connect(self.path)) as con:
            self.assertEqual(con.execute("SELECT count(*) FROM documents").fetchone()[0], 2)

    def test_replacement_failure_preserves_previous_index(self):
        build_database(self.folder, self.path)
        before = self.path.read_bytes()
        with patch.object(Path, "replace", side_effect=PermissionError("fixture")):
            with self.assertRaises(PermissionError):
                build_database(self.folder, self.path)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(list(self.path.parent.glob(f".{self.path.name}.build-*")), [])

    def test_parallel_builds_publish_only_complete_private_databases(self):
        from backend import latex_parser
        other = self.root / "other"
        other.mkdir()
        (other / "TOP-01--other.tex").write_text(r"\chapter{Other}", encoding="utf-8")
        populate = latex_parser._populate_database
        barrier = Barrier(2, timeout=15)
        staged = []

        def overlap(con, *args):
            staged.append(Path(con.execute("PRAGMA database_list").fetchone()[2]))
            barrier.wait()
            return populate(con, *args)

        with patch.object(latex_parser, "_populate_database", side_effect=overlap):
            with ThreadPoolExecutor(max_workers=2) as pool:
                a = pool.submit(build_database, self.folder, self.path)
                b = pool.submit(build_database, other, self.path)
                self.assertEqual(a.result(timeout=30)["documents"], 2)
                self.assertEqual(b.result(timeout=30)["documents"], 1)
        self.assertEqual(len(set(staged)), 2)
        self.assertEqual(list(self.path.parent.glob(f".{self.path.name}.build-*")), [])
        with closing(connect(self.path)) as con:
            self.assertEqual(con.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            ids = {row[0] for row in con.execute("SELECT id FROM documents")}
            self.assertIn(ids, ({"ALG-00", "TOP-00"}, {"TOP-01"}))

    def test_failed_parallel_build_does_not_remove_other_staging(self):
        from backend import latex_parser
        build_database(self.folder, self.path)
        broken = self.root / "broken"
        broken.mkdir()
        (broken / "TOP-02--broken.tex").write_bytes(b"\xff")
        populate = latex_parser._populate_database
        barrier = Barrier(2, timeout=15)
        failed = Event()

        def overlap(con, files, source_dir, *args):
            barrier.wait()
            if source_dir == self.folder:
                if not failed.wait(timeout=15):
                    raise AssertionError("failed build did not finish")
            return populate(con, files, source_dir, *args)

        def fail_build():
            try:
                build_database(broken, self.path)
            finally:
                failed.set()

        with patch.object(latex_parser, "_populate_database", side_effect=overlap):
            with ThreadPoolExecutor(max_workers=2) as pool:
                bad = pool.submit(fail_build)
                good = pool.submit(build_database, self.folder, self.path)
                with self.assertRaises(UnicodeDecodeError):
                    bad.result(timeout=30)
                self.assertEqual(good.result(timeout=30)["documents"], 2)
        self.assertEqual(list(self.path.parent.glob(f".{self.path.name}.build-*")), [])
        with closing(connect(self.path)) as con:
            self.assertEqual(con.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            self.assertEqual(con.execute("SELECT count(*) FROM documents").fetchone()[0], 2)

    def test_cli_closes_connection_on_normal_and_early_return(self):
        build_database(self.folder, self.path)
        for args in (["stats"], ["graph", "--format", "tsv"],
                     ["show", "--label", "missing"]):
            with self.subTest(args=args):
                con = connect(self.path)
                with patch("backend.latex_parser.connect", return_value=con):
                    with redirect_stdout(io.StringIO()):
                        main([*args, "--db", str(self.path)])
                with self.assertRaises(sqlite3.ProgrammingError):
                    con.execute("SELECT 1")

    def test_cli_closes_connection_on_exception(self):
        build_database(self.folder, self.path)
        con = connect(self.path)
        with patch("backend.latex_parser.connect", return_value=con):
            with patch("backend.latex_parser.get_stats", side_effect=RuntimeError("fixture")):
                with self.assertRaises(RuntimeError):
                    main(["stats", "--db", str(self.path)])
        with self.assertRaises(sqlite3.ProgrammingError):
            con.execute("SELECT 1")

    def test_reproducibility(self):
        r1=build_database(self.folder,self.path)
        r2=build_database(self.folder,self.path)
        for k in ("documents","entities","labels","references","missing_references"):
            self.assertEqual(r1[k],r2[k])


if __name__ == "__main__":
    unittest.main()