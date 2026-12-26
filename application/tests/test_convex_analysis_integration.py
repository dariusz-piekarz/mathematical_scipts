"""Identity, template, exact cross-volume reference targets and active AWY contract."""
import json,re,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"application"))
from backend.latex_parser import parse_document
from backend.generator import MODULE_ID, PROJECT_TEMPLATE_KEYS

class ConvexAnalysisIntegration(unittest.TestCase):
    def test_polish_dual_space_terminology(self):
        forbidden = re.compile(r"\b(?:dual|bidual|przeddual)(?:em|u|e|a|owi|ach|ami|om|y)?\b", re.IGNORECASE)
        for book in ("convex_analysis", "convex_geometry"):
            for path in (ROOT / "chapters/pl" / book).glob("*.tex"):
                text = path.read_text(encoding="utf-8")
                # Internal stable identifiers are not Polish mathematical prose.
                text = re.sub(r"\\(?:label|ref|atlasref)\{[^{}]*\}", "", text)
                self.assertIsNone(forbidden.search(text), path)

    def test_book_order_and_template(self):
        manifest=json.loads((ROOT/"catalog/books.json").read_text(encoding="utf-8"))
        book=next(b for b in manifest["books"] if b["id"]=="convex_analysis" and b["language"]=="pl")
        text=(ROOT/book["entrypoint"]).read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/[^{}]+)\}",text),book["chapters"])
        self.assertEqual([(ROOT/p).name[:2] for p in book["chapters"]],
                         [f"{i:02}" for i in range(1,len(book["chapters"])+1)])
        self.assertEqual(sorted(book["chapters"]),sorted(p.relative_to(ROOT).as_posix() for p in (ROOT/"chapters/pl/convex_analysis").glob("*.tex")))
        self.assertEqual((ROOT/"application/config/preambles/AWY.tex").read_text(encoding="utf-8").strip(),
                         text.split(r"\begin{document}",1)[0].strip())
        self.assertEqual(PROJECT_TEMPLATE_KEYS["AWY"],"AWY")

    def test_extended_convex_function_identity_and_refs(self):
        p=next((ROOT/"chapters/pl/convex_analysis").glob("01-*.tex"))
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"AWY-01")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels={label.name for label in doc.labels}
        self.assertEqual(len(labels),len(doc.labels))
        for name in ("awy:def:effective-domain-proper","awy:def:convex-function","awy:thm:convex-effective-domain","awy:thm:finite-convex-combination","awy:thm:support-function-convex"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        am1=next((root/"mathematical_analysis_i").glob("26-*.tex"))
        am2=next((root/"mathematical_analysis_ii").glob("20-*.tex"))
        fsg=next((root/"function_space_geometry").glob("04-*.tex"))
        gwy4=next((root/"convex_geometry").glob("04-*.tex"))
        gwy5=next((root/"convex_geometry").glob("05-*.tex"))
        expected={"AM1-26::ma1:def:convex-function":am1,
                  "AM2-20::ma2:def:convex-function":am2,
                  "FSG-04::def:convex-fun16":fsg,
                  "AM1-26::ma1:thm:jensen":am1,
                  "GWY-05::gwy:def:support-function":gwy5,
                  "GWY-05::gwy:thm:support-sublinear":gwy5,
                  "GWY-04::gwy:thm:metric-projection":gwy4}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_epigraph_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:2]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[1]
        self.assertEqual(doc.id,"AWY-02")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:epigraph-convex","awy:thm:lsc-epigraph","awy:thm:convex-envelope","awy:thm:closed-convex-envelope"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";gwy=root/"convex_geometry";am1=next((root/"mathematical_analysis_i").glob("26-*.tex"))
        expected={"GWY-01::gwy:thm:affine-images":next(gwy.glob("01-*.tex")),
                  "GWY-07::gwy:thm:caratheodory":next(gwy.glob("07-*.tex")),
                  "AM1-26::ma1:ex:convex-endpoint":am1,
                  "AM1-26::ma1:thm:convex-first-derivative":am1}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_convex_operations_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:3]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[2]
        self.assertEqual(doc.id,"AWY-03")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:positive-convex-sums","awy:thm:convex-supremum","awy:thm:perspective-convex","awy:thm:partial-minimization-convex","awy:thm:compact-partial-minimization"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";gwy4=next((root/"convex_geometry").glob("04-*.tex"));am1=next((root/"mathematical_analysis_i").glob("26-*.tex"))
        expected={"AM1-26::ma1:prop:convex-combinations":am1,
                  "GWY-04::gwy:thm:distance-convex":gwy4,
                  "GWY-04::gwy:thm:distance-lipschitz":gwy4}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_convex_regularity_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:4]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[3]
        self.assertEqual(doc.id,"AWY-04")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:lem:convex-local-bound-lipschitz","awy:thm:convex-relative-interior-lipschitz","awy:thm:banach-convex-regularity","awy:thm:convex-radial-limit"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";gwy=root/"convex_geometry";am1=next((root/"mathematical_analysis_i").glob("26-*.tex"));gt=next((root/"general_topology").glob("11-*.tex"));la=next((root/"linear_algebra").glob("01-*.tex"))
        expected={"GWY-02::gwy:thm:nonempty-ri":next(gwy.glob("02-*.tex")),
                  "GWY-24::gwy:def:banach-mazur-distance":next(gwy.glob("24-*.tex")),
                  "AM1-26::ma1:thm:convex-local-lipschitz":am1,
                  "GT-11::thm:topog-baire-metryczne":gt,
                  "LA-01::thm:lin-baza-z-generatorow-zorn":la,
                  "GWY-02::gwy:thm:ri-segment":next(gwy.glob("02-*.tex")),
                  "AM1-26::ma1:ex:convex-endpoint":am1}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_convex_directional_derivatives_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:5]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[4]
        self.assertEqual(doc.id,"AWY-05")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:directional-derivative-exists","awy:thm:directional-sublinear","awy:thm:directional-linearity-gateaux","awy:thm:gateaux-convex-first-order","awy:cor:hessian-convexity"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";rtpc=next((root/"extended_differentiation_integration").glob("17-*.tex"));am2=next((root/"mathematical_analysis_ii").glob("20-*.tex"));am1=next((root/"mathematical_analysis_i").glob("26-*.tex"))
        expected={f"RTPC-17::{label}":rtpc for label in ("def:directional14","rtpc:def:hadamard-directional","def:gateaux14","def:frechet14","rtpc:def:hadamard","rtpc:thm:hadamard-compact","thm:l1-gateaux14","thm:frechet-implies-gateaux14")}
        expected.update({f"AM2-20::{label}":am2 for label in ("ma2:thm:convex-local-global","ma2:thm:convex-first-order","ma2:thm:convex-second-order","ma2:ex:strict-convex-flat-hessian")})
        expected["AM1-26::ma1:thm:convex-first-derivative"]=am1
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_strong_convexity_and_smoothness_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:6]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[5]
        self.assertEqual(doc.id,"AWY-06")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:strict-strong-convexity","awy:def:uniform-convexity-modulus","awy:thm:strong-convex-first-order","awy:thm:baillon-haddad","awy:cor:baillon-haddad-open-domain"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";rtpc=next((root/"extended_differentiation_integration").glob("17-*.tex"));am2=next((root/"mathematical_analysis_ii").glob("20-*.tex"));am1=next((root/"mathematical_analysis_i").glob("26-*.tex"));fsg=next((root/"function_space_geometry").glob("04-*.tex"))
        expected={f"AM2-20::{label}":am2 for label in ("ma2:def:convex-function","ma2:def:strong-convexity","ma2:thm:strong-convexity-criteria")}
        expected.update({"FSG-04::def:strong-convex16":fsg,
                         "RTPC-17::ma2:cor:quadratic-remainder":rtpc,
                         "AM1-26::ma1:thm:convex-first-derivative":am1})
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_jensen_logconvex_quasiconvex_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:7]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[6]
        self.assertEqual(doc.id,"AWY-07")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:bochner-jensen","awy:thm:strict-jensen-equality","awy:cor:strong-jensen","awy:thm:logconvex-integral","awy:thm:quasiconvex-first-order"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";rtpc=next((root/"extended_differentiation_integration").glob("22-*.tex"));me=next((root/"measure_theory").glob("14-*.tex"));fa=next((root/"functional_analysis").glob("07-*.tex"))
        expected={f"RTPC-22::{label}":rtpc for label in ("thm:bochner-criterion15b","thm:bochner-fubini15b")}
        expected.update({f"ME-14::{label}":me for label in ("thm:jensen-14","thm:holder-14")})
        expected["FA-07::thm:strong-separation"]=fa
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_subgradient_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:8]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[7]
        self.assertEqual(doc.id,"AWY-08")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:subgradient","awy:thm:subgradient-directional-characterization","awy:thm:interior-subgradient-support","awy:thm:ri-subgradient","awy:thm:subgradient-singleton-gateaux"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";rtpc=next((root/"extended_differentiation_integration").glob("17-*.tex"));fsg=next((root/"function_space_geometry").glob("04-*.tex"));fa6=next((root/"functional_analysis").glob("06-*.tex"));fa9=next((root/"functional_analysis").glob("09-*.tex"))
        expected={f"FSG-04::{label}":fsg for label in ("def:subgrad16","prop:subgrad16","ex:norm-subgrad16")}
        expected.update({f"FA-06::{label}":fa6 for label in ("thm:hb-real","thm:hb-normed")})
        expected["FA-09::cor:alaoglu-norm"]=fa9
        expected["RTPC-17::thm:l1-gateaux14"]=rtpc
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_subgradient_calculus_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:9]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[8]
        self.assertEqual(doc.id,"AWY-09")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:lem:perturbation-support","awy:thm:subgradient-sum-rule","awy:thm:subgradient-affine-chain","awy:thm:subgradient-finite-max","awy:thm:subgradient-affine-supremum"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";fa=root/"functional_analysis";gwy=root/"convex_geometry"
        expected={"GWY-02::gwy:thm:ri-affine-image":next(gwy.glob("02-*.tex")),
                  "FA-07::thm:strong-separation":next(fa.glob("07-*.tex")),
                  "FA-08::thm:slaby-dual":next(fa.glob("08-*.tex")),
                  "FA-09::cor:alaoglu-norm":next(fa.glob("09-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_tangent_normal_optimality_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:10]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[9]
        self.assertEqual(doc.id,"AWY-10")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:radial-tangent-cone","awy:thm:tangent-sequential","awy:thm:normal-tangent-polar","awy:thm:polyhedral-normal","awy:thm:constrained-fermat"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";fa=root/"functional_analysis";gwy=root/"convex_geometry"
        expected={"GWY-15::gwy:thm:tangent-normal-polar":next(gwy.glob("15-*.tex")),
                  "GWY-03::gwy:def:dual-polar-cone":next(gwy.glob("03-*.tex")),
                  "GWY-10::gwy:lem:finitely-generated-cone-closed":next(gwy.glob("10-*.tex")),
                  "FA-07::thm:strong-separation":next(fa.glob("07-*.tex")),
                  "FA-13::thm:projection-convex13":next(fa.glob("13-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_fenchel_conjugation_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:11]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[10]
        self.assertEqual(doc.id,"AWY-11")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:fenchel-conjugate","awy:thm:fenchel-young","awy:thm:subgradient-conjugate-one-way","awy:thm:norm-conjugates","awy:thm:conjugate-affine-transformations"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        expected={"PDE-23::lem:pde23-legendre":next((root/"partial_differential_equations").glob("23-*.tex")),
                  "RRZ-29::rrz:thm:legendre-hamilton":next((root/"ordinary_differential_equations").glob("29-*.tex")),
                  "FA-07::thm:strong-separation":next((root/"functional_analysis").glob("07-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_fenchel_moreau_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:12]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[11]
        self.assertEqual(doc.id,"AWY-12")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:biconjugate","awy:thm:fenchel-moreau-lcs","awy:cor:fenchel-moreau-dual-pair","awy:thm:biconjugate-closed-envelope","awy:thm:subgradient-conjugate-equivalence"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";fa=root/"functional_analysis"
        expected={"FA-07::thm:strong-separation":next(fa.glob("07-*.tex")),
                  "FA-08::thm:slaba-baza":next(fa.glob("08-*.tex")),
                  "FA-08::thm:slaby-dual":next(fa.glob("08-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_legendre_functions_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:13]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[12]
        self.assertEqual(doc.id,"AWY-13")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:essentially-smooth-strict","awy:thm:essential-smooth-subgradient-domain","awy:lem:strict-gradient-open","awy:thm:legendre-duality","awy:cor:legendre-hessian-inverse"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        expected={"AM2-21::ma2:thm:inverse-function":next((root/"mathematical_analysis_ii").glob("21-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_conjugate_calculus_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:14]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[13]
        self.assertEqual(doc.id,"AWY-14")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:infimal-convolution","awy:thm:infimal-convolution-conjugate","awy:thm:infimal-convolution-attainment","awy:thm:conjugate-sum-rule","awy:thm:conjugate-affine-chain","awy:thm:conjugate-marginal"):
            self.assertIn(name,labels)
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set())
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_recession_minimization_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:15]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[14]
        self.assertEqual(doc.id,"AWY-15")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:recession-function","awy:thm:recession-epigraph","awy:thm:recession-support-dual-domain","awy:thm:coercivity-criteria","awy:thm:coercive-minimum","awy:thm:supercoercivity-criteria"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";gwy=next((root/"convex_geometry").glob("03-*.tex"))
        expected={f"GWY-03::{label}":gwy for label in ("gwy:thm:single-ray-recession","gwy:thm:recession-cone","gwy:thm:bounded-recession")}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_banach_minimization_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:16]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[15]
        self.assertEqual(doc.id,"AWY-16")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:weak-compact-sublevel-minimum","awy:thm:reflexive-direct-method","awy:thm:strong-convex-banach-minimum","awy:thm:weakstar-direct-method"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";fa=root/"functional_analysis";fsg=root/"function_space_geometry"
        expected={"FA-26::thm:reflexive-ball26":next(fa.glob("26-*.tex")),
                  "FA-26::thm:eberlein-smulian26":next(fa.glob("26-*.tex")),
                  "FA-09::cor:alaoglu-norm":next(fa.glob("09-*.tex")),
                  "FA-09::thm:weakstar-metrizable-equicont":next(fa.glob("09-*.tex")),
                  "FSG-04::thm:direct-method16":next(fsg.glob("04-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_fenchel_rockafellar_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:17]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[16]
        self.assertEqual(doc.id,"AWY-17")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:fenchel-rockafellar-problems","awy:thm:fenchel-rockafellar-weak","awy:thm:fenchel-rockafellar-strong","awy:thm:fenchel-rockafellar-kkt","awy:thm:fenchel-duality-value-biconjugate"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";gwy=next((root/"convex_geometry").glob("02-*.tex"))
        expected={"GWY-02::gwy:thm:ri-affine-image":gwy}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_perturbation_slater_kkt_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:18]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[17]
        self.assertEqual(doc.id,"AWY-18")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:lagrangian-dual","awy:thm:lagrangian-saddle-optimality","awy:thm:lagrange-perturbation-strong","awy:thm:slater-condition","awy:thm:convex-kkt","awy:cor:lagrange-sensitivity"):
            self.assertIn(name,labels)
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set())
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_minimax_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:19]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[18]
        self.assertEqual(doc.id,"AWY-19")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:minimax-weak","awy:thm:von-neumann-minimax","awy:lem:simplex-cover-weights","awy:thm:sion-minimax","awy:cor:sion-saddle"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl";gwy=next((root/"convex_geometry").glob("04-*.tex"));at=next((root/"algebraic_topology").glob("20-*.tex"))
        expected={"GWY-04::gwy:thm:point-separation":gwy,
                  "GWY-04::gwy:thm:firm-projection":gwy,
                  "TOP-20::ch:lefschetz-v10":at}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_epi_mosco_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:20]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[19]
        self.assertEqual(doc.id,"AWY-20")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:epi-pk-convergence","awy:thm:epi-limit-properties","awy:thm:epi-minimum-stability","awy:thm:mosco-minimum-stability","awy:thm:mosco-prox-convergence"):
            self.assertIn(name,labels)
        fa=next((ROOT/"chapters/pl/functional_analysis").glob("26-*.tex"))
        expected={"FA-26::thm:reflexive-ball26":fa,"FA-26::thm:eberlein-smulian26":fa}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_monotone_cyclic_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:21]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[20]
        self.assertEqual(doc.id,"AWY-21")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:monotone-relation","awy:def:cyclic-monotonicity","awy:thm:rockafellar-cyclic-monotone","awy:thm:linear-cyclic-symmetric"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        fa=next((root/"functional_analysis").glob("13-*.tex"))
        pde=next((root/"partial_differential_equations").glob("26-*.tex"))
        expected={"FA-13::thm:riesz-hilbert13":fa,"PDE-26::def:pde26-monotone":pde}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_maximal_monotone_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:22]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[21]
        self.assertEqual(doc.id,"AWY-22")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:prop:maximal-pair","awy:lem:kirszbraun-one-point","awy:thm:minty-surjectivity","awy:lem:ekeland-variational","awy:thm:subgradient-maximal-banach","awy:thm:maximal-lipschitz-perturbation"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        fa=root/"functional_analysis"
        pde=next((root/"partial_differential_equations").glob("26-*.tex"))
        expected={"FA-10::cor:uniform-boundedness":next(fa.glob("10-*.tex")),
                  "FA-26::thm:reflexive-ball26":next(fa.glob("26-*.tex")),
                  "PDE-26::def:pde26-monotone":pde,"PDE-26::thm:pde26-minty":pde}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_resolvent_proximal_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:23]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[22]
        self.assertEqual(doc.id,"AWY-23")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:firm-nonexp-equivalences","awy:thm:resolvent-firm-correspondence","awy:prop:resolvent-identity","awy:thm:prox-resolvent","awy:thm:moreau-decomposition"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        fa=next((root/"functional_analysis").glob("13-*.tex"))
        fsg=next((root/"function_space_geometry").glob("04-*.tex"))
        gwy=next((root/"convex_geometry").glob("04-*.tex"))
        expected={"FA-13::thm:projection-convex13":fa,
                  "FSG-04::thm:prox16":fsg,"GWY-04::gwy:thm:firm-projection":gwy}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_moreau_yosida_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:24]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[23]
        self.assertEqual(doc.id,"AWY-24")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:moreau-smooth-gradient","awy:thm:moreau-pointwise-limit","awy:thm:moreau-envelope-duality","awy:thm:yosida-minimal-section"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl/functional_analysis"
        fa13=next(root.glob("13-*.tex"))
        fa26=next(root.glob("26-*.tex"))
        expected={"FA-13::thm:projection-convex13":fa13,
                  "FA-26::thm:reflexive-ball26":fa26,"FA-26::thm:eberlein-smulian26":fa26}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_bregman_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:25]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[24]
        self.assertEqual(doc.id,"AWY-25")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:def:bregman-divergence","awy:prop:bregman-three-point","awy:thm:bregman-legendre-dual","awy:thm:bregman-projection-variational","awy:prop:bregman-prox-optimality"):
            self.assertIn(name,labels)
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_integral_functionals_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:26]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[25]
        self.assertEqual(doc.id,"AWY-26")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:lem:carath-measurable-composition","awy:thm:integral-convex-lsc","awy:thm:integral-conjugate","awy:thm:integral-subdifferential","awy:thm:integral-frechet-growth"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl/measure_theory"
        me15=next(root.glob("15-*.tex"))
        me08=next(root.glob("08-*.tex"))
        expected={"ME-15::thm:dual-lp-15":me15,"ME-15::thm:dual-l1-15":me15,"ME-08::thm:fatou":me08}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_matrix_convex_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:27]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[26]
        self.assertEqual(doc.id,"AWY-27")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:trace-functional-convex","awy:thm:trace-gradient","awy:def:operator-convex","awy:thm:operator-convex-log","awy:thm:operator-jensen-compression"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl/linear_algebra"
        la14=next(root.glob("14-*.tex"))
        la16=next(root.glob("16-*.tex"))
        la17=next(root.glob("17-*.tex"))
        expected={"LA-14::cor:lin14-hermitian-unitary":la14,
                  "LA-14::thm:lin14-rayleigh":la14,
                  "LA-16::def:lin-positive-block-order":la16,
                  "LA-17::thm:lin-spectral-ky-fan":la17}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_variational_inequalities_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:28]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[27]
        self.assertEqual(doc.id,"AWY-28")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:thm:vi-minty-equivalence","awy:thm:vi-strong-lipschitz","awy:lem:kkm","awy:thm:vi-weakcompact-existence","awy:thm:equilibrium-kyfan"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        fa13=next((root/"functional_analysis").glob("13-*.tex"))
        fa26=next((root/"functional_analysis").glob("26-*.tex"))
        pde=next((root/"partial_differential_equations").glob("29-*.tex"))
        expected={"FA-13::thm:projection-convex13":fa13,
                  "FA-26::thm:reflexive-ball26":fa26,
                  "PDE-29::thm:pde29-existence":pde}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_prekopa_leindler_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_analysis").glob("*.tex"))[:29]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[28]
        self.assertEqual(doc.id,"AWY-29")
        self.assertEqual(doc.domain,"analiza wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("awy:lem:quantile-transport","awy:lem:monotone-change-measure","awy:thm:prekopa-leindler","awy:thm:prekopa-marginal","awy:thm:logconcave-density-measure"):
            self.assertIn(name,labels)
        root=ROOT/"chapters/pl"
        gmt=next((root/"geometric_measure_theory").glob("02-*.tex"))
        am1=next((root/"mathematical_analysis_i").glob("17-*.tex"))
        me04=next((root/"measure_theory").glob("04-*.tex"))
        me12=next((root/"measure_theory").glob("12-*.tex"))
        gwy=next((root/"convex_geometry").glob("17-*.tex"))
        expected={"GMT-02::thm:FTC-lebesgue-25":gmt,
                  "AM1-17::ma1:thm:monotone-countable-discontinuities":am1,
                  "ME-04::thm:lebesgue-outer-regular":me04,
                  "ME-12::thm:tonelli-12":me12,
                  "GWY-17::gwy:thm:brunn-minkowski":gwy}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

if __name__=="__main__":
    unittest.main()
