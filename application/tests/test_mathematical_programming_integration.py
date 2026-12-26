"""Identity, template, exact cross-volume reference targets and active PRMO contract."""
import json,re,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"application"))
from backend.latex_parser import parse_document
from backend.generator import MODULE_ID, PROJECT_TEMPLATE_KEYS

class ProgrammingIntegration(unittest.TestCase):
    def test_book_order_and_template(self):
        manifest=json.loads((ROOT/"catalog/books.json").read_text(encoding="utf-8"))
        book=next(b for b in manifest["books"] if b["id"]=="mathematical_programming" and b["language"]=="pl")
        text=(ROOT/book["entrypoint"]).read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/[^{}]+)\}",text),book["chapters"])
        self.assertEqual([(ROOT/p).name[:2] for p in book["chapters"]],
                         [f"{i:02}" for i in range(1,len(book["chapters"])+1)])
        self.assertEqual(sorted(book["chapters"]),sorted(p.relative_to(ROOT).as_posix() for p in (ROOT/"chapters/pl/mathematical_programming").glob("*.tex")))
        self.assertEqual((ROOT/"application/config/preambles/PRMO.tex").read_text(encoding="utf-8").strip(),
                         text.split(r"\begin{document}",1)[0].strip())
        self.assertEqual(PROJECT_TEMPLATE_KEYS["PRMO"],"PRMO")
    def test_models_identity_and_refs(self):
        p=next((ROOT/"chapters/pl/mathematical_programming").glob("01-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-01")
        self.assertEqual(doc.domain,"programowanie matematyczne i optymalizacja")
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels={label.name for label in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:def:mathematical-program","prmo:def:optimal-value-status","prmo:thm:reformulation-preserves","prmo:prop:relaxation-bound","prmo:ex:resource-allocation"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        awy=root/"convex_analysis";gwy=root/"convex_geometry";la=root/"linear_algebra";fa=root/"functional_analysis";ts=root/"control_theory"
        expected={"FA-13::thm:projection-convex13":next(fa.glob("13-*.tex")),
                  "AWY-01::awy:cor:convex-extension-constraint":next(awy.glob("01-*.tex")),
                  "AWY-15::awy:thm:coercive-minimum":next(awy.glob("15-*.tex")),
                  "GWY-10::gwy:def:polyhedron-polytope":next(gwy.glob("10-*.tex")),
                  "LA-16::def:lin-positive-block-order":next(la.glob("16-*.tex")),
                  "LA-16::thm:lin-positive-block-definite":next(la.glob("16-*.tex")),
                  "AWY-27::awy:thm:trace-functional-convex":next(awy.glob("27-*.tex")),
                  "TS-25::def:ts25-lmi":next(ts.glob("25-*.tex")),
                  "AWY-02::awy:thm:epigraph-convex":next(awy.glob("02-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_optimality_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("02-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-02")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        first=next((root/"mathematical_programming").glob("01-*.tex"))
        labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),8)
        for target in refs:
            mod,label=target.split("::")
            self.assertTrue(mod.startswith("AWY-"))
            path=next((root/"convex_analysis").glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_accuracy_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("03-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-03")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("0[12]-*.tex"):
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),8)
        for target in refs:
            mod,label=target.split("::")
            book={"AWY":"convex_analysis","LA":"linear_algebra"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_lp_geometry_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("04-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-04")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),7)
        for target in refs:
            mod,label=target.split("::")
            book={"GWY":"convex_geometry","LA":"linear_algebra"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_lp_duality_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("05-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-05")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("0[1-4]-*.tex"):
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),3)
        for target in refs:
            mod,label=target.split("::")
            book={"GWY":"convex_geometry","FA":"functional_analysis","AWY":"convex_analysis"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_simplex_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("06-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-06")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("0[1-5]-*.tex"):
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"LA-15::thm:lin15-plu"})
        owner=next((root/"linear_algebra").glob("15-*.tex"))
        other=parse_document(owner.read_text(encoding="utf-8"),owner.relative_to(ROOT).as_posix())
        self.assertEqual(other.id,"LA-15")
        self.assertEqual(sum(l.name=="thm:lin15-plu" for l in other.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_simplex_variants_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("07-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-07")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("0[1-6]-*.tex"):
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"LA-15::thm:lin15-plu"})
        owner=next((root/"linear_algebra").glob("15-*.tex"))
        other=parse_document(owner.read_text(encoding="utf-8"),owner.relative_to(ROOT).as_posix())
        self.assertEqual(other.id,"LA-15")
        self.assertEqual(sum(l.name=="thm:lin15-plu" for l in other.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_lp_sensitivity_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("08-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-08")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("0[1-7]-*.tex"):
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),3)
        for target in refs:
            mod,label=target.split("::")
            book={"GWY":"convex_geometry","AWY":"convex_analysis"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_ellipsoid_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("09-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-09")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("0[1-8]-*.tex"):
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),6)
        for target in refs:
            mod,label=target.split("::")
            book={"GWY":"convex_geometry","LA":"linear_algebra"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_interior_point_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("10-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-10")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("0[1-9]-*.tex"):
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),3)
        for target in refs:
            mod,label=target.split("::")
            book={"AWY":"convex_analysis","LA":"linear_algebra"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_conic_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("11-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-11")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),8)
        for target in refs:
            mod,label=target.split("::")
            book={"AWY":"convex_analysis","LA":"linear_algebra","GWY":"convex_geometry","FA":"functional_analysis","TS":"control_theory"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_qp_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("12-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-12")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("*.tex"):
            if first==p: continue
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),3)
        for target in refs:
            mod,label=target.split("::")
            book={"AWY":"convex_analysis","LA":"linear_algebra"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_socp_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("13-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-13")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("*.tex"):
            if first==p: continue
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),3)
        for target in refs:
            mod,label=target.split("::")
            book={"GWY":"convex_geometry","LA":"linear_algebra"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_sdp_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("14-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-14")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("*.tex"):
            if first==p: continue
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),3)
        for target in refs:
            mod,label=target.split("::")
            book={"TS":"control_theory","LA":"linear_algebra","AWY":"convex_analysis"}[mod.split("-")[0]]
            path=next((root/book).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_conic_interior_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("15-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-15")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for first in (root/"mathematical_programming").glob("*.tex"):
            if first==p: continue
            labels|={l.name for l in parse_document(first.read_text(encoding="utf-8"),first.relative_to(ROOT).as_posix()).labels}
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"LA-14::thm:lin14-real-spectral"})
        owner=next((root/"linear_algebra").glob("14-*.tex"))
        other=parse_document(owner.read_text(encoding="utf-8"),owner.relative_to(ROOT).as_posix())
        self.assertEqual(other.id,"LA-14")
        self.assertEqual(sum(l.name=="thm:lin14-real-spectral" for l in other.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_geometric_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("16-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-16")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),3)
        for target in refs:
            mod,label=target.split("::")
            self.assertTrue(mod.startswith("AWY-"))
            path=next((root/"convex_analysis").glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_gradient_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("17-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-17")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),2)
        for target in refs:
            mod,label=target.split("::")
            self.assertEqual(mod,"AWY-06")
            path=next((root/"convex_analysis").glob("06-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_accelerated_gradient_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("18-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-18")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-06::awy:thm:descent-lemma","AWY-06::awy:thm:strong-convex-first-order"})
        owner=next((root/"convex_analysis").glob("06-*.tex"))
        other=parse_document(owner.read_text(encoding="utf-8"),owner.relative_to(ROOT).as_posix())
        for ref in refs:
            mod,label=ref.split("::")
            self.assertEqual(other.id,mod)
            self.assertEqual(sum(l.name==label for l in other.labels),1)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_newton_trust_region_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("19-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-19")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:newton-local-quadratic","prmo:thm:trust-region-kkt","prmo:prop:cauchy-trust-step","prmo:thm:trust-region-global"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_quasi_newton_cg_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("20-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-20")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:bfgs-positive","prmo:prop:lbfgs-two-loop","prmo:thm:cg-krylov","prmo:thm:cg-chebyshev","prmo:prop:fr-descent"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"LA-14::thm:lin14-real-spectral","LA-15::prop:lin15-positive-root"})
        for ref in refs:
            mod,label=ref.split("::")
            owner=next((root/"linear_algebra").glob(mod.split("-")[1]+"-*.tex"))
            other=parse_document(owner.read_text(encoding="utf-8"),owner.relative_to(ROOT).as_posix())
            self.assertEqual(other.id,mod)
            self.assertEqual(sum(l.name==label for l in other.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_least_squares_identity_and_refs(self):
        import subprocess
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("21-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-21")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:prop:ls-qr","prmo:thm:tikhonov-general","prmo:thm:gn-zero-residual","prmo:thm:lm-step"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        paths={
            "LA-13":next((root/"linear_algebra").glob("13-*.tex")),
            "LA-15":next((root/"linear_algebra").glob("15-*.tex")),
            "AWY-16":next((root/"convex_analysis").glob("16-*.tex")),
            "P4-13":root/"probability_volume_iv/13-regresja-liniowa-estymacja-diagnostyka-i-predykcja.tex"
        }
        self.assertEqual(refs,{"LA-13::thm:lin13-normal-equations","LA-15::thm:lin15-qr","LA-15::thm:lin15-pseudoinverse","LA-15::prop:lin15-positive-root","AWY-16::awy:ex:tikhonov-reflexive","P4-13::thm:ols-formula"})
        for ref in refs:
            mod,label=ref.split("::")
            path=paths[mod];rel=path.relative_to(ROOT).as_posix()
            raw=path.read_text(encoding="utf-8") if path.exists() else subprocess.check_output(["git","show","HEAD:"+rel],cwd=ROOT,text=True)
            owner=parse_document(raw,rel)
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_convex_constrained_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("22-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-22")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:projected-convex-rate","prmo:thm:fw-convex-rate","prmo:prop:simplex-projection"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        paths={
            "GWY-04":next((root/"convex_geometry").glob("04-*.tex")),
            "AWY-06":next((root/"convex_analysis").glob("06-*.tex")),
            "AWY-10":next((root/"convex_analysis").glob("10-*.tex"))
        }
        self.assertEqual(refs,{"GWY-04::gwy:thm:metric-projection","GWY-04::gwy:thm:projection-variational","GWY-04::gwy:thm:firm-projection","AWY-06::awy:thm:descent-lemma","AWY-10::awy:def:normal-cone"})
        for ref in refs:
            mod,label=ref.split("::")
            path=paths[mod];owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_block_coordinate_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("23-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-23")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:lem:block-descent","prmo:thm:cyclic-block-stationarity","prmo:thm:random-block-strong","prmo:thm:random-block-convex"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-06::awy:thm:descent-lemma"})
        path=next((root/"convex_analysis").glob("06-*.tex"))
        owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"AWY-06")
        self.assertEqual(sum(l.name=="awy:thm:descent-lemma" for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_subgradient_bundle_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("24-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-24")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:subgradient-best-rate","prmo:thm:subgradient-diminishing","prmo:thm:kelley-gap","prmo:thm:bundle-null-steps"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        paths={"AWY-08":next((root/"convex_analysis").glob("08-*.tex")),
               "GWY-04":next((root/"convex_geometry").glob("04-*.tex"))}
        self.assertEqual(refs,{"AWY-08::awy:def:subgradient","AWY-08::awy:thm:interior-subgradient-support","AWY-08::awy:ex:absolute-subdifferential","AWY-08::awy:thm:subgradient-affine-support","GWY-04::gwy:thm:firm-projection"})
        for ref in refs:
            mod,label=ref.split("::")
            path=paths[mod];owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_proximal_methods_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("25-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-25")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:prox-point-convergence","prmo:thm:ista-rate","prmo:thm:fista-rate","prmo:prop:soft-thresholding"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-23::awy:def:proximal-map","AWY-23::awy:thm:prox-resolvent","AWY-24::awy:thm:moreau-smooth-gradient","AWY-23::awy:ex:prox-projection","AWY-09::awy:thm:subgradient-sum-rule","AWY-06::awy:thm:descent-lemma","AWY-08::awy:ex:absolute-subdifferential"})
        for ref in refs:
            mod,label=ref.split("::")
            path=next((root/"convex_analysis").glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_splitting_admm_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("26-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-26")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:dr-fixed-points","prmo:thm:dr-convergence","prmo:def:admm","prmo:thm:admm-residual-convergence"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-23::awy:thm:resolvent-firm-correspondence","AWY-23::awy:thm:firm-nonexp-equivalences","AWY-23::awy:thm:prox-resolvent","AWY-09::awy:thm:subgradient-sum-rule","AWY-22::awy:thm:subgradient-maximal-banach","AWY-18::awy:thm:lagrangian-saddle-optimality","AWY-08::awy:prop:subgradient-minimum-monotonicity"})
        for ref in refs:
            mod,label=ref.split("::")
            path=next((root/"convex_analysis").glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_primal_dual_saddle_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("27-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-27")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:pdhg-ergodic","prmo:thm:extragradient","prmo:thm:mirror-prox-gap"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        expected={"AWY-19::awy:ex:minimax-equality-no-saddle","AWY-12::awy:thm:fenchel-moreau-lcs","AWY-23::awy:thm:prox-resolvent","AWY-22::awy:thm:subgradient-maximal-banach","AWY-22::awy:prop:maximal-graph-closure","AWY-28::awy:def:variational-inequality","GWY-04::gwy:thm:projection-variational","AWY-25::awy:def:bregman-divergence","AWY-25::awy:prop:bregman-three-point"}
        self.assertEqual(refs,expected)
        for ref in refs:
            mod,label=ref.split("::")
            family="convex_analysis" if mod.startswith("AWY") else "convex_geometry"
            path=next((root/family).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_nonlinear_local_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("28-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-28")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:fritz-john","prmo:thm:nlp-kkt-mfcq","prmo:thm:nlp-sonc","prmo:thm:nlp-sosc"):
            self.assertIn(name,labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        paths={
            "AM2-22":next((root/"mathematical_analysis_ii").glob("22-*.tex")),
            "GWY-04":next((root/"convex_geometry").glob("04-*.tex")),
            "AWY-18":next((root/"convex_analysis").glob("18-*.tex"))
        }
        self.assertEqual(refs,{"AM2-22::ma2:thm:implicit-function","GWY-04::gwy:thm:projection-variational","AWY-18::awy:thm:convex-kkt"})
        for ref in refs:
            mod,label=ref.split("::")
            path=paths[mod];owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_penalty_augmented_lagrangian_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("29-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-29")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:quadratic-penalty-limit","prmo:thm:exact-penalty-saddle","prmo:thm:multiplier-dual-prox","prmo:thm:multiplier-convergence","prmo:prop:inequality-augmented-lagrangian"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-18::awy:thm:lagrangian-saddle-optimality"})
        path=next((root/"convex_analysis").glob("18-*.tex"))
        owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"AWY-18")
        self.assertEqual(sum(l.name=="awy:thm:lagrangian-saddle-optimality" for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_sqp_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("30-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-30")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:lem:sqp-kkt-nonsingular","prmo:thm:sqp-local-quadratic","prmo:thm:sqp-merit-descent","prmo:ex:maratos"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_nonlinear_ip_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("31-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-31")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:nlp-ip-newton","prmo:thm:nlp-ip-residual-globalization","prmo:thm:nlp-ip-limit","prmo:cor:nlp-ip-gap"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_nonconvex_unconstrained_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("32-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-32")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:cubic-subproblem","prmo:thm:cubic-complexity","prmo:thm:dc-descent","prmo:thm:convex-majorization"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-06::awy:thm:strong-convex-first-order"})
        path=next((root/"convex_analysis").glob("06-*.tex"))
        owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"AWY-06")
        self.assertEqual(sum(l.name=="awy:thm:strong-convex-first-order" for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_global_continuous_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("33-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-33")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:mccormick-hull","prmo:thm:lipschitz-branch-bound","prmo:prop:interval-inclusion","prmo:prop:moment-lower"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"ALG-01::st:V-ideal","AP-01::aa:prz:real-zero-set-not-radical"})
        paths={"ALG-01":next((root/"algebraic_geometry").glob("01-*.tex")),"AP-01":next((root/"commutative_algebra").glob("01-*.tex"))}
        for ref in refs:
            mod,label=ref.split("::")
            path=paths[mod];owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_derivative_free_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("34-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-34")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:lem:positive-spanning","prmo:thm:direct-search-complexity","prmo:prop:finite-difference-noise","prmo:prop:nelder-mead-affine"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-06::awy:thm:descent-lemma"})
        path=next((root/"convex_analysis").glob("06-*.tex"))
        owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"AWY-06")
        self.assertEqual(sum(l.name=="awy:thm:descent-lemma" for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_mixed_integer_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("35-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-35")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:prop:binary-encoding","prmo:thm:big-m-correct","prmo:thm:binary-continuous-product","prmo:thm:integer-hull-objective"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_integer_bb_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("36-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-36")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:prop:integer-branch","prmo:lem:bb-invariant","prmo:thm:bb-finite","prmo:ex:bb-knapsack"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_integer_cutting_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("37-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-37")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:cg-cut","prmo:thm:gomory-fractional","prmo:prop:cover-cut","prmo:thm:branch-cut-finite"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_mixed_nonlinear_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("38-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-38")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:prop:miqp-conic","prmo:prop:minlp-relaxation","prmo:lem:oa-fixed-assignment","prmo:thm:oa-finite"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-18::awy:thm:convex-kkt"})
        path=next((root/"convex_analysis").glob("18-*.tex"))
        owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"AWY-18")
        self.assertEqual(sum(l.name=="awy:thm:convex-kkt" for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_decomposition_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("39-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-39")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:dw-master","prmo:thm:column-generation","prmo:thm:benders-optimality","prmo:thm:benders-feasibility","prmo:thm:benders-finite"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"GWY-10::gwy:cor:polytope-equivalence"})
        path=next((root/"convex_geometry").glob("10-*.tex"))
        owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"GWY-10")
        self.assertEqual(sum(l.name=="gwy:cor:polytope-equivalence" for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_network_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("40-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-40")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:tu-integrality","prmo:thm:flow-lp-dual","prmo:cor:assignment-integrality","prmo:thm:shortest-path-lp","prmo:thm:knapsack-dp"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(len(refs),16)
        families={"GW":"graph_and_knot_theory","GWY":"convex_geometry","TS":"control_theory",
                  "GRF":"graph_theory","AGRF":"graph_algorithms","TGRF":"topological_graph_theory",
                  "DGR":"discrete_geometry","TWZ":"knot_theory"}
        alias_rows=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
        aliases={(r["old_document"],r["old_label"]):(r["target_document"],r["target_label"]) for r in alias_rows}
        for ref in refs:
            mod,label=ref.split("::")
            mod,label=aliases.get((mod,label),(mod,label))
            family=mod.split("-")[0]
            path=next((root/families[family]).glob(mod.split("-")[1]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_stochastic_programming_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("41-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-41")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:stochastic-deterministic-equivalent","prmo:prop:evpi","prmo:prop:cvar-quantile","prmo:thm:saa-uniform"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"P1-08::ch:lln"})
        path=next((root/"probability_volume_i").glob("08-*.tex"))
        owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"P1-08")
        self.assertEqual(sum(l.name=="ch:lln" for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_robust_chance_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("42-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-42")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:robust-box","prmo:thm:robust-polyhedral","prmo:thm:gaussian-chance","prmo:prop:moment-chance"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"AWY-19::awy:thm:sion-minimax","TS-24::ch:ts24-robustness","P1-06::eq:normal"})
        paths={"AWY-19":next((root/"convex_analysis").glob("19-*.tex")),"TS-24":next((root/"control_theory").glob("24-*.tex")),"P1-06":next((root/"probability_volume_i").glob("06-*.tex"))}
        for ref in refs:
            mod,label=ref.split("::")
            path=paths[mod];owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_large_scale_stochastic_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("43-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-43")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:sgd-nonconvex","prmo:thm:sgd-strong-convex","prmo:prop:minibatch-variance","prmo:prop:svrg-variance"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"P1-10::ch:condexp","AWY-06::awy:thm:descent-lemma","AWY-06::awy:thm:strong-convex-first-order"})
        paths={"P1-10":next((root/"probability_volume_i").glob("10-*.tex")),"AWY-06":next((root/"convex_analysis").glob("06-*.tex"))}
        for ref in refs:
            mod,label=ref.split("::")
            path=paths[mod];owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,mod)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

    def test_multiobjective_laboratory_identity_and_refs(self):
        root=ROOT/"chapters/pl"
        p=next((root/"mathematical_programming").glob("44-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"PRMO-44")
        self.assertFalse(doc.warnings,doc.warnings)
        labels={l.name for l in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("prmo:thm:weighted-pareto","prmo:thm:pareto-supported","prmo:prop:epsilon-pareto","prmo:prop:scaling-certificate"):
            self.assertIn(name,labels)
        for previous in (root/"mathematical_programming").glob("*.tex"):
            if previous!=p:
                old=parse_document(previous.read_text(encoding="utf-8"),previous.relative_to(ROOT).as_posix())
                labels.update(l.name for l in old.labels)
        refs={r.target for r in doc.references if r.command=="atlasref"}
        self.assertEqual(refs,{"GWY-04::gwy:cor:separation-open"})
        path=next((root/"convex_geometry").glob("04-*.tex"))
        owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"GWY-04")
        self.assertEqual(sum(l.name=="gwy:cor:separation-open" for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in refs for r in doc.references))

if __name__=="__main__":
    unittest.main()
