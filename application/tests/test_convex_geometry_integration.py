"""Identity, template, exact reference targets and active GWY source contract."""
import json
from pathlib import Path
import re
import sys
import unittest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"application"))
from backend.latex_parser import parse_document
from backend.generator import MODULE_ID, PROJECT_TEMPLATE_KEYS

class ConvexGeometryIntegration(unittest.TestCase):
    def test_historical_gmt_aliases_remain_valid(self):
        aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
        for old,label,new in (
            ("GMT-03","thm:hausdorff-lipschitz-26","GMT-04"),
            ("GMT-03","thm:hausdorff-calibration-26","GMT-04"),
            ("GMT-03","lem:hausdorff-threshold-26","GMT-05"),
            ("GMT-05","thm:rademacher-28","GMT-08"),
            ("GMT-05","thm:lipschitz-area-coarea-28","GMT-11"),
            ("GMT-05","lem:c1-general-area-28","GMT-10"),
            ("GMT-05","thm:graph-area-28","GMT-10"),
            ("GMT-06","lem:dg-relative-isoperimetric","GMT-20"),
        ):
            self.assertIn({"old_document":old,"old_label":label,"target_document":new,"target_label":label},aliases)
            path=next((ROOT/"chapters/pl/geometric_measure_theory").glob(new[-2:]+"-*.tex"))
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            self.assertEqual(owner.id,new)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)

    def test_book_order_and_template(self):
        manifest=json.loads((ROOT/"catalog/books.json").read_text(encoding="utf-8"))
        book=next(b for b in manifest["books"] if b["id"]=="convex_geometry" and b["language"]=="pl")
        text=(ROOT/book["entrypoint"]).read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/[^{}]+)\}",text),book["chapters"])
        self.assertEqual([(ROOT/p).name[:2] for p in book["chapters"]],
                         [f"{i:02}" for i in range(1,len(book["chapters"])+1)])
        self.assertEqual(sorted(book["chapters"]),sorted(p.relative_to(ROOT).as_posix() for p in (ROOT/"chapters/pl/convex_geometry").glob("*.tex")))
        self.assertEqual((ROOT/"application/config/preambles/GWY.tex").read_text(encoding="utf-8").strip(),
                         text.split(r"\begin{document}",1)[0].strip())
        self.assertEqual(PROJECT_TEMPLATE_KEYS["GWY"],"GWY")

    def test_reader_identity_and_refs(self):
        p=ROOT/"chapters/pl/convex_geometry/01-zbiory-wypukle-i-otoczki.tex"
        doc=parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix())
        self.assertEqual(doc.id,"GWY-01")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels={label.name for label in doc.labels}
        self.assertIn("gwy:thm:convex-hull-formula",labels)
        self.assertEqual(len(labels),len(doc.labels))
        expected={
            "GMK-42::gmk:ch:afiniczna":"chapters/pl/model_geometries/42-przestrzen-afiniczna-i-przeksztalcenia.tex",
            "GMK-43::gmk:thm:afin-bary-znaki":"chapters/pl/model_geometries/43-trojkat-afiniczny-wspolrzedne-barycentryczne.tex",
        }
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document((ROOT/path).read_text(encoding="utf-8"),path)
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_relative_interior_reader_identity_and_refs(self):
        names=("01-zbiory-wypukle-i-otoczki.tex","02-wnetrze-wzgledne-domkniecie-i-brzeg.tex")
        docs=[]
        for name in names:
            path=ROOT/"chapters/pl/convex_geometry"/name
            docs.append(parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix()))
        doc=docs[1]
        self.assertEqual(doc.id,"GWY-02")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertIn("gwy:thm:ri-segment",labels)
        self.assertIn("gwy:thm:ri-affine-image",labels)
        self.assertTrue(all(r.target in labels for r in doc.references),doc.references)

    def test_cone_reader_identity_and_refs(self):
        names=("01-zbiory-wypukle-i-otoczki.tex","02-wnetrze-wzgledne-domkniecie-i-brzeg.tex",
               "03-stozki-i-kierunki-recesji.tex")
        docs=[]
        for name in names:
            path=ROOT/"chapters/pl/convex_geometry"/name
            docs.append(parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix()))
        doc=docs[2]
        self.assertEqual(doc.id,"GWY-03")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertIn("gwy:thm:bounded-recession",labels)
        self.assertIn("gwy:def:dual-polar-cone",labels)
        fa=next((ROOT/"chapters/pl/functional_analysis").glob("07-*.tex"))
        owner=parse_document(fa.read_text(encoding="utf-8"),fa.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"FA-07")
        self.assertEqual(sum(l.name=="def:polar" for l in owner.labels),1)
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},{"FA-07::def:polar"})
        self.assertTrue(all(r.target in labels or r.target=="FA-07::def:polar" for r in doc.references))

    def test_projection_reader_identity_and_refs(self):
        names=("01-zbiory-wypukle-i-otoczki.tex","02-wnetrze-wzgledne-domkniecie-i-brzeg.tex",
               "03-stozki-i-kierunki-recesji.tex","04-rzuty-i-hiperplaszczyzny-podpierajace.tex")
        docs=[]
        for name in names:
            path=ROOT/"chapters/pl/convex_geometry"/name
            docs.append(parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix()))
        doc=docs[3]
        self.assertEqual(doc.id,"GWY-04")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertIn("gwy:thm:metric-projection",labels)
        self.assertIn("gwy:thm:proper-separation",labels)
        expected={
            "FA-07::thm:strong-separation":next((ROOT/"chapters/pl/functional_analysis").glob("07-*.tex")),
            "FA-07::thm:supporting-hyperplane":next((ROOT/"chapters/pl/functional_analysis").glob("07-*.tex")),
            "LA-13::def:lin13-rzut":next((ROOT/"chapters/pl/linear_algebra").glob("13-*.tex"))
        }
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_support_gauge_polar_reader_identity_and_refs(self):
        names=("01-zbiory-wypukle-i-otoczki.tex","02-wnetrze-wzgledne-domkniecie-i-brzeg.tex",
               "03-stozki-i-kierunki-recesji.tex","04-rzuty-i-hiperplaszczyzny-podpierajace.tex",
               "05-funkcja-podparcia-i-zbiory-polarne.tex")
        docs=[]
        for name in names:
            path=ROOT/"chapters/pl/convex_geometry"/name
            docs.append(parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix()))
        doc=docs[4]
        self.assertEqual(doc.id,"GWY-05")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertIn("gwy:thm:bipolar",labels)
        self.assertIn("gwy:thm:gauge-support-duality",labels)
        fa05=next((ROOT/"chapters/pl/functional_analysis").glob("05-*.tex"))
        fa07=next((ROOT/"chapters/pl/functional_analysis").glob("07-*.tex"))
        la14=next((ROOT/"chapters/pl/linear_algebra").glob("14-*.tex"))
        expected={"FA-05::def:gauge":fa05,"FA-05::thm:minkowski":fa05,
                  "FA-07::def:polar":fa07,"FA-07::thm:bipolar":fa07,
                  "LA-14::thm:lin14-real-spectral":la14}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_faces_reader_identity_and_refs(self):
        names=("01-zbiory-wypukle-i-otoczki.tex","02-wnetrze-wzgledne-domkniecie-i-brzeg.tex",
               "03-stozki-i-kierunki-recesji.tex","04-rzuty-i-hiperplaszczyzny-podpierajace.tex",
               "05-funkcja-podparcia-i-zbiory-polarne.tex","06-sciany-punkty-ekstremalne-i-eksponowane.tex")
        docs=[]
        for name in names:
            path=ROOT/"chapters/pl/convex_geometry"/name
            docs.append(parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix()))
        doc=docs[5]
        self.assertEqual(doc.id,"GWY-06")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertIn("gwy:thm:minkowski-extreme",labels)
        self.assertIn("gwy:thm:straszewicz",labels)
        fa09=next((ROOT/"chapters/pl/functional_analysis").glob("09-*.tex"))
        owner=parse_document(fa09.read_text(encoding="utf-8"),fa09.relative_to(ROOT).as_posix())
        self.assertEqual(owner.id,"FA-09")
        expected={"FA-09::thm:krein-milman","FA-09::def:extreme-face9"}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},expected)
        for target in expected:
            self.assertEqual(sum(l.name==target.split("::")[1] for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_caratheodory_reader_identity_and_refs(self):
        names=("01-zbiory-wypukle-i-otoczki.tex","02-wnetrze-wzgledne-domkniecie-i-brzeg.tex",
               "03-stozki-i-kierunki-recesji.tex","04-rzuty-i-hiperplaszczyzny-podpierajace.tex",
               "05-funkcja-podparcia-i-zbiory-polarne.tex","06-sciany-punkty-ekstremalne-i-eksponowane.tex",
               "07-twierdzenia-caratheodoryego-i-radona.tex")
        docs=[]
        for name in names:
            path=ROOT/"chapters/pl/convex_geometry"/name
            docs.append(parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix()))
        doc=docs[6]
        self.assertEqual(doc.id,"GWY-07")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertIn("gwy:thm:caratheodory",labels)
        self.assertIn("gwy:thm:radon",labels)
        self.assertIn("gwy:thm:approx-caratheodory",labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_helly_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("0[12345678]-*.tex"))
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),8)
        doc=docs[7]
        self.assertEqual(doc.id,"GWY-08")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:helly","gwy:thm:helly-infinite","gwy:thm:jung","gwy:thm:centerpoint"):
            self.assertIn(name,labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_tverberg_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("0[123456789]-*.tex"))
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),9)
        doc=docs[8]
        self.assertEqual(doc.id,"GWY-09")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:colorful-caratheodory","gwy:thm:tverberg","gwy:thm:colorful-helly","gwy:thm:fractional-helly"):
            self.assertIn(name,labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_polyhedra_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:10]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),10)
        doc=docs[9]
        self.assertEqual(doc.id,"GWY-10")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:minkowski-weyl","gwy:thm:polyhedral-cone","gwy:thm:vertex-active-rank","gwy:thm:pointed-polyhedron-vertices"):
            self.assertIn(name,labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_face_lattice_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:11]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),11)
        doc=docs[10]
        self.assertEqual(doc.id,"GWY-11")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:polyhedral-minimal-face","gwy:thm:polar-face-duality","gwy:thm:normal-cone-active","gwy:thm:normal-fan"):
            self.assertIn(name,labels)
        self.assertTrue(all(r.target in labels for r in doc.references))

    def test_combinatorics_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:12]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),12)
        doc=docs[11]
        self.assertEqual(doc.id,"GWY-12")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:polytope-euler","gwy:thm:dehn-sommerville","gwy:thm:cyclic-neighborly","gwy:thm:stacked-construction"):
            self.assertIn(name,labels)
        directory=ROOT/"chapters/pl/algebraic_topology"
        at03=next(directory.glob("03-*.tex"));at04=next(directory.glob("04-*.tex"));at05=next(directory.glob("05-*.tex"))
        expected={"TOP-04::def:cw-kompleks":at04,"TOP-05::thm:warstwa-komorek":at05,
                  "TOP-05::thm:komorkowa-singularna":at05,"TOP-03::thm:homologia-char-zero":at03,
                  "TOP-03::thm:euler-homologia":at03,"TOP-05::thm:homologia-sfer":at05}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_disjoint_union_notation(self):
        paths=[next((ROOT/"chapters/pl/convex_geometry").glob(f"{n:02}-*.tex")) for n in (7,8,9)]
        for path in paths:
            source=path.read_text(encoding="utf-8")
            self.assertIn(r"\sqcup",source)
            self.assertNotIn(r"\dot\cup",source)
            self.assertNotIn(r"\dotcup",source)
            self.assertNotRegex(source,r"\\sqcup[A-Za-z]")
        self.assertIn(r"I\cap J=\varnothing",paths[0].read_text(encoding="utf-8"))

    def test_zonotope_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:13]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),13)
        doc=docs[12]
        self.assertEqual(doc.id,"GWY-13")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:minkowski-normal-fan","gwy:thm:zonotope-chambers","gwy:thm:planar-zonotopes","gwy:thm:zonotope-volume"):
            self.assertIn(name,labels)
        directory=ROOT/"chapters/pl/measure_theory"
        expected={"ME-12::thm:tonelli-12":next(directory.glob("12-*.tex")),"ME-13::thm:linear-change-13":next(directory.glob("13-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_hausdorff_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:14]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),14)
        doc=docs[13]
        self.assertEqual(doc.id,"GWY-14")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:hausdorff-support-isometry","gwy:thm:blaschke-selection","gwy:thm:polytope-hausdorff-approximation","gwy:thm:hausdorff-volume-continuity"):
            self.assertIn(name,labels)
        gt=ROOT/"chapters/pl/general_topology";me=ROOT/"chapters/pl/measure_theory"
        gt21=next(gt.glob("21-*.tex"));gt22=next(gt.glob("22-*.tex"));me04=next(me.glob("04-*.tex"));
        expected={"GT-21::def:topog21-hausdorff":gt21,"GT-21::thm:topog21-hausdorff-metric":gt21,
                  "GT-21::thm:topog21-complete":gt21,"GT-21::thm:topog21-compact-metric":gt21,
                  "GT-22::def:topog22-kuratowski":gt22,"GT-22::prop:topog22-kuratowski-dist":gt22,
                  "ME-02::thm:measure-continuity":next(me.glob("02-*.tex")),"ME-04::lem:hyperplane-null":me04,
                  "ME-04::thm:invariance-lebesgue":me04,"ME-13::thm:linear-change-13":next(me.glob("13-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_radial_boundary_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:15]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),15)
        doc=docs[14]
        self.assertEqual(doc.id,"GWY-15")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:radial-gauge-polar","gwy:thm:support-differentiability","gwy:thm:regular-boundary-polar-duality","gwy:thm:convex-boundary-ae-regular"):
            self.assertIn(name,labels)
        az=ROOT/"chapters/pl/complex_analysis_i";gmt=ROOT/"chapters/pl/geometric_measure_theory"
        az31=next(az.glob("31-*.tex"));gmt03=next(gmt.glob("04-*.tex"))
        expected={"AZ1-24::az1:def:polar-set":next(az.glob("24-*.tex")),
                  "AZ1-31::az1:thm:starlike-criterion":az31,"AZ1-31::az1:thm:convex-criterion":az31,
                  "GMT-04::thm:hausdorff-lipschitz-26":gmt03,"GMT-04::thm:hausdorff-calibration-26":gmt03,
                  "GMT-08::thm:rademacher-28":next(gmt.glob("08-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_curvature_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:16]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        self.assertEqual(len(docs),16)
        doc=docs[15]
        self.assertEqual(doc.id,"GWY-16")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:convex-curvature-nonnegative","gwy:thm:convex-gauss-map-homeo","gwy:thm:support-curvature-radii","gwy:cor:planar-support-perimeter-area"):
            self.assertIn(name,labels)
        dg=ROOT/"chapters/pl/differential_geometry_and_topology";am=ROOT/"chapters/pl/mathematical_analysis_ii";az=ROOT/"chapters/pl/complex_analysis_i";gmt=ROOT/"chapters/pl/geometric_measure_theory"
        dg14=next(dg.glob("14-*.tex"))
        expected={"DG-14::def:druga-forma-podstawowa":dg14,"DG-14::thm:egregium":dg14,
                  "AM2-22::ma2:thm:implicit-function":next(am.glob("22-*.tex")),"AM2-21::ma2:thm:inverse-function":next(am.glob("21-*.tex")),
                  "AM2-35::ma2:thm:curve-c1-length":next(am.glob("35-*.tex")),"GMT-05::lem:hausdorff-threshold-26":next(gmt.glob("05-*.tex")),
                  "AM2-40::ma2:ex:green-area":next(am.glob("40-*.tex")),"AM2-36::ma2:cor:line-first-speed":next(am.glob("36-*.tex")),
                  "AZ1-31::az1:thm:convex-criterion":next(az.glob("31-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_brunn_minkowski_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:17]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[16]
        self.assertEqual(doc.id,"GWY-17")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:brunn-minkowski","gwy:cor:bm-compact-convex","gwy:cor:bm-volume-concavity","gwy:thm:brunn-section-concavity"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";am=ROOT/"chapters/pl/mathematical_analysis_i"
        me12=next(me.glob("12-*.tex"))
        expected={"ME-12::thm:tonelli-12":me12,"ME-12::thm:fubini-12":me12,
                  "ME-13::thm:linear-change-13":next(me.glob("13-*.tex")),
                  "AM1-26::ma1:ex:jensen-amgm":next(am.glob("26-*.tex")),
                  "AM1-30::ma1:thm:riemann-fundamental":next(am.glob("30-*.tex")),
                  "AM1-31::ma1:thm:integration-substitution":next(am.glob("31-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_steiner_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:18]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[17]
        self.assertEqual(doc.id,"GWY-18")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:steiner-polytope","gwy:thm:steiner","gwy:thm:intrinsic-volume-independence","gwy:thm:intrinsic-surface","gwy:thm:intrinsic-mean-width"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";gmt=ROOT/"chapters/pl/geometric_measure_theory"
        expected={"ME-12::thm:tonelli-12":next(me.glob("12-*.tex")),
                  "GMT-04::thm:hausdorff-lipschitz-26":next(gmt.glob("04-*.tex")),
                  "GMT-11::thm:lipschitz-area-coarea-28":next(gmt.glob("11-*.tex")),
                  "GMT-10::lem:c1-general-area-28":next(gmt.glob("10-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_mixed_volume_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:19]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[18]
        self.assertEqual(doc.id,"GWY-19")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:mixed-volume-polynomial","gwy:thm:mixed-volume-multilinearity","gwy:thm:mixed-volume-monotonicity","gwy:thm:mixed-area-measure"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";am=ROOT/"chapters/pl/mathematical_analysis_ii"
        expected={"ME-12::thm:tonelli-12":next(me.glob("12-*.tex")),
                  "ME-13::thm:linear-change-13":next(me.glob("13-*.tex")),
                  "ME-21::thm:compact-riesz-21":next(me.glob("21-*.tex")),
                  "AM2-12::ma2:thm:approx-stone-weierstrass":next(am.glob("12-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_geometric_inequality_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:20]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[19]
        self.assertEqual(doc.id,"GWY-20")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:minkowski-first-inequality","gwy:thm:convex-isoperimetric","gwy:thm:alexandrov-fenchel","gwy:thm:af-mixed-logconcavity","gwy:cor:urysohn"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";gmt=ROOT/"chapters/pl/geometric_measure_theory"
        expected={"ME-14::thm:minkowski-14":next(me.glob("14-*.tex")),
                  "GMT-20::lem:dg-relative-isoperimetric":next(gmt.glob("20-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_minkowski_problem_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:21]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[20]
        self.assertEqual(doc.id,"GWY-21")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:surface-area-gauss-pushforward","gwy:thm:discrete-minkowski-existence","gwy:thm:minkowski-area-existence","gwy:thm:smooth-minkowski-equation","gwy:cor:christoffel-equation"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";gmt=ROOT/"chapters/pl/geometric_measure_theory"
        gmt5=next(gmt.glob("08-*.tex"))
        expected={"ME-12::thm:tonelli-12":next(me.glob("12-*.tex")),
                  "GMT-08::thm:rademacher-28":gmt5,
                  "GMT-11::thm:lipschitz-area-coarea-28":next(gmt.glob("11-*.tex")),
                  "GMT-10::lem:c1-general-area-28":next(gmt.glob("10-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_cauchy_kubota_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:22]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[21]
        self.assertEqual(doc.id,"GWY-22")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:cauchy-projection","gwy:thm:cauchy-average-brightness","gwy:thm:kubota","gwy:thm:projection-body","gwy:thm:section-concavity-general"):
            self.assertIn(name,labels)
        tg=ROOT/"chapters/pl/topological_groups";gmt=ROOT/"chapters/pl/geometric_measure_theory"
        haar=next(tg.glob("07-*.tex"))
        expected={"GMT-10::thm:graph-area-28":next(gmt.glob("10-*.tex")),
                  "ME-12::thm:tonelli-12":next((ROOT/"chapters/pl/measure_theory").glob("12-*.tex")),
                  "GRTOP-07::thm:haar-main-23":haar,
                  "GRTOP-07::thm:haar-unique-23":haar}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_symmetrization_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:23]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[22]
        self.assertEqual(doc.id,"GWY-23")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:steiner-symmetrization","gwy:thm:steiner-approximation-ball","gwy:thm:santalo-point","gwy:thm:blaschke-santalo-symmetric","gwy:thm:blaschke-santalo","gwy:thm:rogers-shephard-difference"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";gmt=ROOT/"chapters/pl/geometric_measure_theory"
        expected={"ME-12::thm:tonelli-12":next(me.glob("12-*.tex")),
                  "ME-13::thm:linear-change-13":next(me.glob("13-*.tex")),
                  "GMT-11::thm:lipschitz-area-coarea-28":next(gmt.glob("11-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_contact_ellipsoid_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:24]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[23]
        self.assertEqual(doc.id,"GWY-24")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:john-ellipsoid-existence","gwy:thm:loewner-ellipsoid-existence","gwy:thm:john-contact-decomposition","gwy:thm:loewner-contact-decomposition","gwy:thm:john-banach-mazur"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";am=ROOT/"chapters/pl/mathematical_analysis_i";al=ROOT/"chapters/pl/linear_algebra"
        expected={"ME-13::thm:linear-change-13":next(me.glob("13-*.tex")),
                  "AM1-26::ma1:ex:jensen-amgm":next(am.glob("26-*.tex")),
                  "LA-14::thm:lin14-real-spectral":next(al.glob("14-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_geometry_of_numbers_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:25]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[24]
        self.assertEqual(doc.id,"GWY-25")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:lattice-fundamental-domain","gwy:lem:blichfeldt","gwy:thm:minkowski-convex-body","gwy:thm:minkowski-second-minima","gwy:thm:dirichlet-simultaneous-minkowski"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";aa=ROOT/"chapters/pl/abstract_algebra"
        pid=next(aa.glob("17-*.tex"))
        expected={"ME-12::thm:tonelli-12":next(me.glob("12-*.tex")),
                  "ME-13::thm:linear-change-13":next(me.glob("13-*.tex")),
                  "AA-17::aa:tw:pid-submodule-free":pid,
                  "AA-17::aa:wn:abelian-fg-structure":pid}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_valuations_ehrhart_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:26]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[25]
        self.assertEqual(doc.id,"GWY-26")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:intrinsic-volume-valuation","gwy:thm:hadwiger-valuation","gwy:thm:ehrhart-polynomial","gwy:thm:ehrhart-macdonald","gwy:cor:pick-theorem"):
            self.assertIn(name,labels)
        top=ROOT/"chapters/pl/algebraic_topology";aa=ROOT/"chapters/pl/abstract_algebra"
        c3=next(top.glob("03-*.tex"));c5=next(top.glob("05-*.tex"))
        expected={"TOP-03::thm:homologia-char-zero":c3,
                  "TOP-03::thm:euler-homologia":c3,
                  "TOP-05::thm:warstwa-komorek":c5,
                  "TOP-05::thm:komorkowa-singularna":c5,
                  "TOP-05::thm:homotopia-singularna":c5,
                  "TOP-05::thm:homologia-sfer":c5,
                  "AA-17::aa:tw:pid-submodule-free":next(aa.glob("17-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

    def test_high_dimensional_geometry_reader_identity_and_refs(self):
        paths=sorted((ROOT/"chapters/pl/convex_geometry").glob("*.tex"))[:27]
        docs=[parse_document(p.read_text(encoding="utf-8"),p.relative_to(ROOT).as_posix()) for p in paths]
        doc=docs[26]
        self.assertEqual(doc.id,"GWY-27")
        self.assertEqual(doc.domain,"geometria wypukła")
        self.assertFalse(doc.warnings)
        labels=[label.name for d in docs for label in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for name in ("gwy:thm:spherical-cap-bound","gwy:cor:levy-concentration","gwy:thm:johnson-lindenstrauss","gwy:thm:isotropic-position","gwy:thm:random-euclidean-section","gwy:thm:dvoretzky-milman"):
            self.assertIn(name,labels)
        me=ROOT/"chapters/pl/measure_theory";al=ROOT/"chapters/pl/linear_algebra"
        expected={"ME-13::thm:change-variables-13":next(me.glob("13-*.tex")),
                  "LA-14::thm:lin14-real-spectral":next(al.glob("14-*.tex"))}
        self.assertEqual({r.target for r in doc.references if r.command=="atlasref"},set(expected))
        for target,path in expected.items():
            owner=parse_document(path.read_text(encoding="utf-8"),path.relative_to(ROOT).as_posix())
            module,label=target.split("::")
            if module.startswith("GMT-") and owner.id != module:
                aliases=json.loads((ROOT/"application/config/ALIASY_PO_SCALENIACH.json").read_text())["qualified_label_aliases"]
                self.assertIn({"old_document":module,"old_label":label,"target_document":owner.id,"target_label":label},aliases)
            else:
                self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references))

if __name__=="__main__":
    unittest.main()
