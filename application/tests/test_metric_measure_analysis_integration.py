"""AMM source identity, order, preamble, and reference resolution."""
import json,re,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'application'))
from backend.latex_parser import parse_document
from backend.generator import MODULE_ID,PROJECT_TEMPLATE_KEYS

class MetricMeasureAnalysisIntegration(unittest.TestCase):
    def test_book_order_and_template(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        text=(ROOT/book['entrypoint']).read_text(encoding='utf-8')
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/[^{}]+)\}",text),book['chapters'])
        self.assertEqual([Path(p).name[:2] for p in book['chapters']],[f'{i:02}' for i in range(1,len(book['chapters'])+1)])
        self.assertEqual(sorted(book['chapters']),sorted(p.relative_to(ROOT).as_posix() for p in (ROOT/'chapters/pl/metric_measure_analysis').glob('*.tex')))
        self.assertEqual((ROOT/'application/config/preambles/AMM.tex').read_text(encoding='utf-8').strip(),text.split(r'\begin{document}',1)[0].strip())
        self.assertEqual(PROJECT_TEMPLATE_KEYS['AMM'],'AMM')
        self.assertIn(r'\hypersetup{pageanchor=false}'+'\n'+r'\maketitle'+'\n'+r'\clearpage'+'\n'+r'\hypersetup{pageanchor=true}',text)

    def test_ch01_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        b=next(b for b in books if b['id']=='metric_measure_analysis')
        p=b['chapters'][0]
        doc=parse_document((ROOT/p).read_text(encoding='utf-8'),p)
        self.assertEqual(doc.id,'AMM-01')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for x in doc.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'ME-02::thm:completion': ('measure_theory', 2), 'ME-20::thm:polish-tight-20': ('measure_theory', 20), 'ME-20::thm:finite-metric-regular-20': ('measure_theory', 20), 'ME-20::def:support-radon-20': ('measure_theory', 20), 'ME-20::thm:support-fullmass-20': ('measure_theory', 20), 'ME-02::def:pushforward': ('measure_theory', 2), 'GMET-02::gmet:thm:product-complete-proper': ('metric_geometry', 2), 'ME-12::thm:product-measure-12': ('measure_theory', 12), 'GMET-26::gmet:thm:alexandrov-full-support': ('metric_geometry', 26)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:2]]
        doc=docs[1]
        self.assertEqual(doc.id,'AMM-02')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMET-22::gmet:thm:doubling-iteration': ('metric_geometry',22),'GMET-04::gmet:lem:compact-complete-total': ('metric_geometry',4),'GMET-22::gmet:thm:assouad-doubling': ('metric_geometry',22),'GMT-01::thm:5r-24': ('geometric_measure_theory',1),'GMT-05::cor:hausdorff-union-26': ('geometric_measure_theory',5)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:3]]
        doc=docs[2]
        self.assertEqual(doc.id,'AMM-03')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMT-01::thm:5r-24': ('geometric_measure_theory',1),'GMET-01::gmet:thm:distance-to-set': ('metric_geometry',1)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:4]]
        doc=docs[3]
        self.assertEqual(doc.id,'AMM-04')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMT-02::ex:gmt02-maximal-not-l1': ('geometric_measure_theory',2),'ME-20::thm:cc-dense-lp-radon-20': ('measure_theory',20),'ME-17::thm:lebesgue-decomp-sigfin-17': ('measure_theory',17),'ME-18::thm:RN-sigfin-18': ('measure_theory',18),'ME-20::thm:polish-tight-20': ('measure_theory',20)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:5]]
        doc=docs[4]
        self.assertEqual(doc.id,'AMM-05')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMET-03::gmet:def:curve-length': ('metric_geometry',3),'GMET-03::gmet:thm:arclength-param': ('metric_geometry',3),'ME-02::def:pushforward': ('measure_theory',2)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:6]]
        doc=docs[5]
        self.assertEqual(doc.id,'AMM-06')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMET-03::gmet:ex:snowflake-no-length': ('metric_geometry',3)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:7]]
        doc=docs[6]
        self.assertEqual(doc.id,'AMM-07')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'FA-07::cor:weak-convex-closure': ('functional_analysis',7)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:8]]
        doc=docs[7]
        self.assertEqual(doc.id,'AMM-08')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:9]]
        doc=docs[8]
        self.assertEqual(doc.id,'AMM-09')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:12]]
        doc=docs[9]
        self.assertEqual(doc.id,'AMM-10')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMET-03::gmet:ex:snowflake-no-length': ('metric_geometry',3)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)
        earlier={x.name for d in docs[:10] for x in d.labels}
        self.assertEqual({r.target for r in doc.references if r.command!='atlasref' and r.target not in earlier},
                         {'amm:cor:speed-integral','amm:thm:metric-speed'})
        self.assertTrue({'amm:thm:keith-zhong','amm:thm:ap-self-improvement',
                         'amm:thm:pi-ap-connectivity','amm:thm:ap-connectivity-pi',
                         'amm:lem:ap-lsc-majorant'} <= set(labels))
        self.assertTrue(book['chapters'][9].endswith('-pi.tex'))

    def test_ch11_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:11]]
        doc=docs[10]
        self.assertEqual(doc.id,'AMM-11')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:12]]
        doc=docs[11]
        self.assertEqual(doc.id,'AMM-12')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMT-08::thm:rademacher-28': ('geometric_measure_theory',8), 'GMET-03::gmet:thm:arclength-param': ('metric_geometry',3), 'ME-09::thm:egorov-9': ('measure_theory',9), 'ME-10::cor:countable-lusin-10': ('measure_theory',10)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)
        self.assertTrue({'amm:thm:kirchheim','amm:cor:md-two-point', 'amm:prop:lip-lip',
                         'amm:thm:cheeger-dimension-bound','amm:thm:cheeger'} <= set(labels))

    def test_ch13_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:13]]
        doc=docs[12]
        self.assertEqual(doc.id,'AMM-13')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMET-15::gmet:def:tangent-cone': ('metric_geometry',15)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:14]]
        doc=docs[13]
        self.assertEqual(doc.id,'AMM-14')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:15]]
        doc=docs[14]
        self.assertEqual(doc.id,'AMM-15')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:16]]
        doc=docs[15]
        self.assertEqual(doc.id,'AMM-16')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:17]]
        doc=docs[16]
        self.assertEqual(doc.id,'AMM-17')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:18]]
        doc=docs[17]
        self.assertEqual(doc.id,'AMM-18')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMT-08::thm:rademacher-28': ('geometric_measure_theory',8), 'GMT-17::thm:gmt17-bv-lsc': ('geometric_measure_theory',17), 'GMT-17::lem:BV-strict-approx': ('geometric_measure_theory',17), 'ME-21::lem:metric-outer-borel-21': ('measure_theory',21), 'ME-03::thm:caratheodory': ('measure_theory',3), 'ME-20::thm:finite-metric-regular-20': ('measure_theory',20)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)
        self.assertTrue({'amm:lem:bv-inner-open','amm:cor:bv-open-subadditive',
                         'amm:thm:metric-bv-radon'} <= set(labels))

    def test_ch19_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:19]]
        doc=docs[18]
        self.assertEqual(doc.id,'AMM-19')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:20]]
        doc=docs[19]
        self.assertEqual(doc.id,'AMM-20')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'ME-15::thm:reflexive-lp-15': ('measure_theory',15), 'FA-14::thm:reflexive-ball26': ('functional_analysis',14), 'FA-14::thm:eberlein-smulian26': ('functional_analysis',14)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:21]]
        doc=docs[20]
        self.assertEqual(doc.id,'AMM-21')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:22]]
        doc=docs[21]
        self.assertEqual(doc.id,'AMM-22')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)
        self.assertTrue({'amm:lem:dg-expansion-of-positivity','amm:thm:harnack',
                         'amm:ex:harnack-dilation-counterexample','amm:thm:oscillation-decay'} <= set(labels))

    def test_ch23_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:23]]
        doc=docs[22]
        self.assertEqual(doc.id,'AMM-23')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'ME-22::thm:prokhorov-22': ('measure_theory',22), 'ME-22::thm:portmanteau-22': ('measure_theory',22), 'DGR-07::thm:dgr-finite-transport-dual': ('discrete_geometry',7)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:24]]
        doc=docs[23]
        self.assertEqual(doc.id,'AMM-24')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMET-03::gmet:def:geodesic-segment': ('metric_geometry',3), 'GMET-04::gmet:thm:proper-lipschitz-compactness': ('metric_geometry',4), 'GMET-10::gmet:thm:cat0-cn': ('metric_geometry',10)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters']]
        doc=docs[24]
        self.assertEqual(doc.id,'AMM-25')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'ME-20::thm:cc-dense-lp-radon-20': ('measure_theory',20),'ME-18::thm:RN-sigfin-18': ('measure_theory',18),'DG-13::thm:wspolrzedne-normalne': ('differential_geometry_and_topology',13),'DG-13::thm:lokalna-minimalnosc-geodezyjnej': ('differential_geometry_and_topology',13),'DG-14::thm:jacobi-wariacja-geodezyjnych': ('differential_geometry_and_topology',14)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:26]]
        doc=docs[25]
        self.assertEqual(doc.id,'AMM-26')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'ME-20::thm:cc-dense-lp-radon-20': ('measure_theory',20)}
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
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:27]]
        doc=docs[26]
        self.assertEqual(doc.id,'AMM-27')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'OP-15::thm:op15-spectral-selfadjoint': ('operator_theory',15)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch28_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters']]
        doc=docs[27]
        self.assertEqual(doc.id,'AMM-28')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        # Forward reference to the independent compact cost duality in AMM-31.
        self.assertEqual(docs[30].id,'AMM-31')
        self.assertEqual(sum(l.name=='amm:thm:compact-cost-duality' for l in docs[30].labels),1)
        self.assertEqual(sum(r.target=='amm:thm:compact-cost-duality' for r in doc.references),2)
        expected={}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch29_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:29]]
        doc=docs[28]
        self.assertEqual(doc.id,'AMM-29')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={
            'AWY-22::awy:thm:subgradient-maximal-banach':('convex_analysis',22),
            'AWY-24::awy:thm:yosida-properties':('convex_analysis',24),
        }
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch30_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:30]]
        doc=docs[29]
        self.assertEqual(doc.id,'AMM-30')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'GMET-19::gmet:thm:pointed-gromov-compactness': ('metric_geometry',19),'HA-18::thm:dt-bessel-kernel': ('harmonic_analysis',18),'HA-14::thm:dt-cz-weak11': ('harmonic_analysis',14),'AZ1-47::az1:thm:gamma-reciprocal-product': ('complex_analysis_i',47),'AZ1-47::az1:thm:gamma-reflection': ('complex_analysis_i',47)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

    def test_ch31_identity_and_references(self):
        books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        book=next(b for b in books if b['id']=='metric_measure_analysis')
        docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in book['chapters'][:31]]
        doc=docs[30]
        self.assertEqual(doc.id,'AMM-31')
        self.assertEqual(doc.domain,'analiza na przestrzeniach metryczno-miarowych')
        self.assertIsNotNone(MODULE_ID.fullmatch(doc.id))
        self.assertFalse(doc.warnings,doc.warnings)
        labels=[x.name for d in docs for x in d.labels];self.assertEqual(len(labels),len(set(labels)))
        expected={'ME-10::cor:countable-lusin-10': ('measure_theory',10),'DG-14::thm:druga-wariacja-energii': ('differential_geometry_and_topology',14),'PRMO-05::prmo:thm:lp-strong-duality': ('mathematical_programming',5),'GMT-08::thm:rademacher-28': ('geometric_measure_theory',8),'GMT-10::thm:gmt10-area-lipschitz': ('geometric_measure_theory',10),'AWY-08::awy:thm:interior-subgradient-support': ('convex_analysis',8),'DG-14::thm:minimalna-bez-sprzezonego-wewnatrz': ('differential_geometry_and_topology',14),'DG-14::thm:jacobi-wariacja-geodezyjnych': ('differential_geometry_and_topology',14)}
        self.assertEqual({r.target for r in doc.references if r.command=='atlasref'},set(expected))
        for target,(bid,i) in expected.items():
            source=next(b for b in books if b['id']==bid)['chapters'][i-1]
            owner=parse_document((ROOT/source).read_text(encoding='utf-8'),source)
            module,label=target.split('::')
            self.assertEqual(owner.id,module)
            self.assertEqual(sum(l.name==label for l in owner.labels),1)
        self.assertTrue(all(r.target in labels or r.target in expected for r in doc.references),doc.references)

if __name__=='__main__':unittest.main()
