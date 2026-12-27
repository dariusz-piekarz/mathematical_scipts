"""GMET source identity, order, preamble, and reference resolution."""
import json,re,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'application'))
from backend.latex_parser import parse_document
from backend.generator import MODULE_ID,PROJECT_TEMPLATE_KEYS

class MetricGeometryIntegration(unittest.TestCase):
    def test_book_order_and_template(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        text=(ROOT/book['entrypoint']).read_text(encoding='utf-8')
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/[^{}]+)\}",text),book['chapters'])
        self.assertEqual([Path(p).name[:2] for p in book['chapters']],[f'{i:02}' for i in range(1,len(book['chapters'])+1)])
        self.assertEqual(sorted(book['chapters']),sorted(p.relative_to(ROOT).as_posix() for p in (ROOT/'chapters/pl/metric_geometry').glob('*.tex')))
        self.assertEqual((ROOT/'application/config/preambles/GMET.tex').read_text(encoding='utf-8').strip(),text.split(r'\begin{document}',1)[0].strip())
        self.assertEqual(PROJECT_TEMPLATE_KEYS['GMET'],'GMET')
        self.assertIn(r'\hypersetup{pageanchor=false}'+'\n'+r'\maketitle'+'\n'+r'\clearpage'+'\n'+r'\hypersetup{pageanchor=true}',text)

    def test_ch01_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        b=next(b for b in books if b['id']=='metric_geometry')
        p=b['chapters'][0]
        doc=parse_document((ROOT/p).read_text(encoding='utf-8'),p)
        self.assertEqual(doc.id,'GMET-01')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for x in doc.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GT-01::def:topog-metryka':('general_topology',1),'GMK-55::gmk:ch:klein-izometrie-podobienstwa':('model_geometries',55),'GWY-14::gwy:def:hausdorff-metric':('convex_geometry',14),'GT-11::def:topog-baire-ciag-cauchyego':('general_topology',11),'GT-10::prop:topog-min-metryka':('general_topology',10),'GMT-04::thm:hausdorff-lipschitz-26':('geometric_measure_theory',4)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch02_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:2]]
        doc=docs[1]
        self.assertEqual(doc.id,'GMET-02')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'GT-04::def:topog-iloczyn':('general_topology',4),'GT-04::def:topog-przestrzen-ilorazowa':('general_topology',4),'ME-14::thm:minkowski-14':('measure_theory',14),'GT-07::thm:topog-tychonoff-iloczyny':('general_topology',7),'GT-10::prop:topog-min-metryka':('general_topology',10),'GMK-11::gmk:prop:sfera-metryka':('model_geometries',11)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch03_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:3]]
        doc=docs[2]
        self.assertEqual(doc.id,'GMET-03')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'AM2-35::ma2:ch:rectifiable-curves':('mathematical_analysis_ii',35),'TGRF-03::prop:tg-length-metric':('topological_graph_theory',3)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch04_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:4]]
        doc=docs[3]
        self.assertEqual(doc.id,'GMET-04')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'DG-13::thm:hopf-rinow-geodezyjne':('differential_geometry_and_topology',13),'GT-11::def:topog-baire-ciag-cauchyego':('general_topology',11),'GT-07::thm:topog-zwartosc-fip':('general_topology',7),'GT-14::def:topog-baire-lokalna-zwartosc':('general_topology',14),'ME-14::thm:riesz-fischer-14':('measure_theory',14),'AM2-19::ma2:thm:ascoli-compact':('mathematical_analysis_ii',19)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch05_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:5]]
        doc=docs[4]
        self.assertEqual(doc.id,'GMET-05')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'FA-14::def:uniform-convex26':('functional_analysis',14),'GWY-15::gwy:def:strictly-convex-body':('convex_geometry',15),'FA-06::cor:norming':('functional_analysis',6),'ME-15::thm:uniform-convexity-15':('measure_theory',15)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch06_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:6]]
        doc=docs[5]
        self.assertEqual(doc.id,'GMET-06')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'FA-13::thm:projection-convex13': ('functional_analysis', 13), 'GWY-04::gwy:thm:metric-projection': ('convex_geometry', 4), 'GWY-08::gwy:thm:jung': ('convex_geometry', 8), 'ME-14::thm:minkowski-14': ('measure_theory', 14)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch07_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:7]]
        doc=docs[6]
        self.assertEqual(doc.id,'GMET-07')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'GMT-08::thm:gmt08-mcshane': ('geometric_measure_theory', 8), 'FA-13::prop:parallelogram13': ('functional_analysis', 13)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch08_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:8]]
        doc=docs[7]
        self.assertEqual(doc.id,'GMET-08')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'GMK-11::gmk:prop:sfera-metryka': ('model_geometries', 11), 'GMK-11::gmk:thm:sfera-odleglosc': ('model_geometries', 11), 'GMK-16::gmk:thm:sfera-cosinus-boki': ('model_geometries', 16), 'GMK-34::gmk:thm:hip-lorentz-distance': ('model_geometries', 34), 'GMK-34::gmk:thm:hip-lorentz-geodesic': ('model_geometries', 34), 'GMK-34::gmk:thm:hip-tangent-lorentz': ('model_geometries', 34), 'GMK-35::gmk:thm:hip-cosinusy-boki': ('model_geometries', 35)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch09_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:9]]
        doc=docs[8]
        self.assertEqual(doc.id,'GMET-09')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch10_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:10]]
        doc=docs[9]
        self.assertEqual(doc.id,'GMET-10')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'FA-14::def:uniform-convex26': ('functional_analysis', 14), 'ME-15::thm:uniform-convexity-15': ('measure_theory', 15)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch11_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:11]]
        doc=docs[10]
        self.assertEqual(doc.id,'GMET-11')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'TOP-04::thm:podnoszenie-nakrycie': ('algebraic_topology', 5), 'TOP-04::thm:uniwersalne-nakrycie': ('algebraic_topology', 5)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch12_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:12]]
        doc=docs[11]
        self.assertEqual(doc.id,'GMET-12')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch13_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:13]]
        doc=docs[12]
        self.assertEqual(doc.id,'GMET-13')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'GT-11::thm:topog-baire-metryczne': ('general_topology', 11), 'GT-07::lem:topog-zwartosc-ultrafiltr-zorn': ('general_topology', 7)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch14_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:14]]
        doc=docs[13]
        self.assertEqual(doc.id,'GMET-14')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch15_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:15]]
        doc=docs[14]
        self.assertEqual(doc.id,'GMET-15')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch16_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters']]
        doc=docs[15]
        self.assertEqual(doc.id,'GMET-16')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        # GMET-16 uses the independently proved cone criterion in GMET-17.
        self.assertEqual(docs[16].id,'GMET-17')
        forward={x.name for x in docs[16].labels}
        self.assertTrue({'gmet:thm:cone-curvature','gmet:eq:cone-cos-cat1'} <= forward)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch17_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:17]]
        doc=docs[16]
        self.assertEqual(doc.id,'GMET-17')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch18_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:18]]
        doc=docs[17]
        self.assertEqual(doc.id,'GMET-18')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'GWY-14::gwy:def:hausdorff-metric': ('convex_geometry', 14), 'GT-21::def:topog21-hausdorff': ('general_topology', 21), 'GT-21::thm:topog21-compact-metric': ('general_topology', 21)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch19_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:19]]
        doc=docs[18]
        self.assertEqual(doc.id,'GMET-19')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch20_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:20]]
        doc=docs[19]
        self.assertEqual(doc.id,'GMET-20')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'GT-07::def:topog-zwartosc-ultrafiltr': ('general_topology',7), 'GT-07::lem:topog-zwartosc-ultrafiltr-zorn': ('general_topology',7), 'GT-07::lem:topog-zwartosc-ultrafiltr-alternatywa': ('general_topology',7), 'GT-07::thm:topog-zwartosc-ultrafiltry': ('general_topology',7)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch21_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:21]]
        doc=docs[20]
        self.assertEqual(doc.id,'GMET-21')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'GMT-05::thm:euclidean-dimension-26': ('geometric_measure_theory',5)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch22_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:22]]
        doc=docs[21]
        self.assertEqual(doc.id,'GMET-22')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'GMT-05::def:gmt05-box-dimensions': ('geometric_measure_theory',5), 'GMT-05::cor:hausdorff-union-26': ('geometric_measure_theory',5), 'GMT-05::thm:euclidean-dimension-26': ('geometric_measure_theory',5)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch23_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:23]]
        doc=docs[22]
        self.assertEqual(doc.id,'GMET-23')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'TGRF-03::def:gw-real-tree': ('topological_graph_theory',3), 'TGRF-03::thm:gw-real-tree-four-point': ('topological_graph_theory',3), 'TGRF-03::thm:gw-real-tree-projection': ('topological_graph_theory',3), 'GT-19::ex:topog-polskie-cantor-baire': ('general_topology',19)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch24_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:24]]
        doc=docs[23]
        self.assertEqual(doc.id,'GMET-24')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'TGRF-19::def:gw-gromov-hyperbolicity': ('topological_graph_theory',19), 'TGRF-03::thm:gw-real-tree-four-point': ('topological_graph_theory',3), 'TGRF-19::cor:gw-cat-minus-one': ('topological_graph_theory',19), 'TGRF-19::def:gw-quasi-isometry': ('topological_graph_theory',19), 'TGRF-19::thm:gw-hyperbolicity-quasi-isometry': ('topological_graph_theory',19), 'TGRF-19::thm:gw-morse-lemma': ('topological_graph_theory',19), 'TGRF-19::prop:gw-quasi-inverse': ('topological_graph_theory',19), 'TGRF-19::thm:gw-boundary-quasi-isometry': ('topological_graph_theory',19)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch25_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:25]]
        doc=docs[24]
        self.assertEqual(doc.id,'GMET-25')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch26_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters']]
        doc=docs[25]
        self.assertEqual(doc.id,'GMET-26')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={'ME-22::thm:portmanteau-22': ('measure_theory',22),'ME-22::thm:prokhorov-22': ('measure_theory',22),'LA-14::thm:lin14-real-spectral': ('linear_algebra',14),'GMT-05::def:hausdorff-dimension-26': ('geometric_measure_theory',5),'GMT-05::cor:hausdorff-union-26': ('geometric_measure_theory',5),'GMT-04::thm:hausdorff-borel-26': ('geometric_measure_theory',4),'ME-20::thm:lch-secondcountable-radon-20': ('measure_theory',20),'GMT-04::thm:hausdorff-lipschitz-26': ('geometric_measure_theory',4),'GMT-04::thm:gmt04-geometric-calibration': ('geometric_measure_theory',4)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch27_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:27]]
        doc=docs[26]
        self.assertEqual(doc.id,'GMET-27')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertTrue(all(r.target in labels for r in doc.references),doc.references)

    def test_ch28_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:28]]
        doc=docs[27]
        self.assertEqual(doc.id,'GMET-28')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected='GMT-02::cor:lebesgue-density-25'
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},{expected})
        ownerbook=next(b for b in books if b['id']=='geometric_measure_theory')
        source=ownerbook['chapters'][1]
        owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
        self.assertEqual(owner.id,'GMT-02')
        self.assertEqual(sum(l.name==expected.split('::')[1] for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target==expected for r in doc.references),doc.references)

    def test_ch29_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:29]]
        doc=docs[28]
        self.assertEqual(doc.id,'GMET-29')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertTrue(all(r.target in labels for r in doc.references),doc.references)

    def test_ch30_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:30]]
        doc=docs[29]
        self.assertEqual(doc.id,'GMET-30')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        self.assertTrue(all(r.target in labels for r in doc.references),doc.references)

    def test_ch31_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:31]]
        doc=docs[30]
        self.assertEqual(doc.id,'GMET-31')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected={
            'GMT-04::thm:hausdorff-lipschitz-26':('geometric_measure_theory',4),
            'GMT-08::thm:rademacher-28':('geometric_measure_theory',8),
            'ME-12::thm:fubini-12':('measure_theory',12),
            'ME-12::thm:tonelli-12':('measure_theory',12),
            'ME-22::thm:portmanteau-22':('measure_theory',22),
        }
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch32_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:32]]
        doc=docs[31]
        self.assertEqual(doc.id,'GMET-32')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected='LST-26::thm:choice-zorn'
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},{expected})
        ownerbook=next(b for b in books if b['id']=='logic_and_set_theory')
        source=next(p for p in ownerbook['chapters'] if '/26-aksjomat-wyboru-' in p)
        owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
        self.assertEqual(owner.id,'LST-26')
        self.assertEqual(sum(l.name==expected.split('::')[1] for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target==expected for r in doc.references),doc.references)

    def test_ch33_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters']]
        doc=docs[32]
        self.assertEqual(doc.id,'GMET-33')
        self.assertEqual(doc.domain,'geometria metryczna')
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        expected='LST-26::thm:choice-zorn'
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},{expected})
        ownerbook=next(b for b in books if b['id']=='logic_and_set_theory')
        source=next(p for p in ownerbook['chapters'] if '/26-aksjomat-wyboru-' in p)
        owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
        self.assertEqual(owner.id,'LST-26')
        self.assertEqual(sum(l.name==expected.split('::')[1] for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target==expected for r in doc.references),doc.references)

    def test_ch34_36_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_geometry')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters']]
        self.assertEqual(len(docs),36)
        labels=[x.name for d in docs for x in d.labels]
        self.assertEqual(len(labels),len(set(labels)))
        for n in (34,35,36):
            doc=docs[n-1]
            self.assertEqual(doc.id,f'GMET-{n:02}')
            self.assertEqual(doc.domain,'geometria metryczna')
            self.assertFalse(doc.warnings,doc.warnings)
            self.assertTrue(all(r.target in labels for r in doc.references),doc.references)
        owners={l.name:d.id for d in docs for l in d.labels}
        self.assertEqual(owners['gmet:thm:petrunin-gluing'],'GMET-16')
        self.assertEqual(owners['gmet:thm:petrunin-gluing-complete-metric'],'GMET-34')
        self.assertEqual(owners['gmet:thm:perelman-stability'],'GMET-26')
        self.assertEqual(owners['gmet:thm:perelman-stability-sequence'],'GMET-36')

if __name__=='__main__':unittest.main()
