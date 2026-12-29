"""AP canonical sources, exact references and synthesis of staged audits."""
import json,re,subprocess,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'application'))
sys.path.insert(0,str(ROOT/'tools'))
from backend.latex_parser import parse_document,module_id
from backend.label_registry import Owner,resolve
from check_math_standards import context_scan

class CommutativeAlgebraIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.books=json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books']
        cls.book=next(b for b in cls.books if b['id']=='commutative_algebra')
        cls.docs=[parse_document((ROOT/p).read_text(encoding='utf-8'),p) for p in cls.book['chapters']]
        cls.matrix=json.loads((ROOT/'audits/commutative_algebra/2026-12-29-AP-aktywacja-macierz.json').read_text())['chapters']

    def test_book_order_and_preamble(self):
        master=(ROOT/self.book['entrypoint']).read_text(encoding='utf-8')
        self.assertEqual(len(self.book['chapters']),40)
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/[^{}]+)\}",master),self.book['chapters'])
        self.assertEqual(sorted(self.book['chapters']),sorted(p.relative_to(ROOT).as_posix() for p in (ROOT/'chapters/pl/commutative_algebra').glob('*.tex')))
        self.assertIn(r'\date{40 rozdziałów}',master)
        self.assertIn(r'\hypersetup{pageanchor=false}'+'\n'+r'\maketitle'+'\n'+r'\clearpage'+'\n'+r'\hypersetup{pageanchor=true}',master)
        def uncomment(s):
            return '\n'.join(l for l in s.splitlines() if not l.startswith('%')).strip()
        self.assertEqual(uncomment((ROOT/'application/config/preambles/AP.tex').read_text()),uncomment(master.split(r'\title{',1)[0]))

    def test_exact_sources_and_labels(self):
        all_labels=[]
        supplements={5,10,13,16,22}
        for i,(p,d) in enumerate(zip(self.book['chapters'],self.docs),1):
            with self.subTest(chapter=i):
                f=ROOT/p;s=f.read_text(encoding='utf-8')
                self.assertEqual(d.id,f'AP-{i:02}')
                self.assertEqual(d.domain,'algebra przemienna')
                self.assertEqual(Path(p).name[:2],f'{i:02}')
                self.assertFalse(d.warnings,d.warnings)
                self.assertEqual(self.matrix[d.id]['path'],p)
                blob=subprocess.check_output(['git','hash-object',str(f)],text=True).strip()
                self.assertEqual(blob,self.matrix[d.id]['active_blob'])
                if i>=23 or i in supplements:
                    self.assertEqual(f.read_bytes(),(ROOT/'drafts/pl/commutative_algebra'/f.name).read_bytes())
                self.assertEqual(len(re.findall(r'\\chapter(?:\[[^\]]*\])?\{',s)),1)
                self.assertGreater(s.count(r'\begin{proof}'),0)
                self.assertEqual(s.count(r'\begin{proof}'),s.count(r'\end{proof}'))
                self.assertFalse(re.search(r'(?<![\\A-Za-z])(?:qquad|quad)\b',s))
                self.assertFalse(re.search(r'tożsamoś|prymarn|CAT-2[34]',s,re.I))
                self.assertFalse(re.search(r'\bmap(?:a|y|ę|ie|ą)\b',s,re.I))
                self.assertFalse(re.search(r'\\begin\{(?:zadanie|exercise|problem|cwiczenie)\}',s))
                self.assertFalse(context_scan(s,p))
                all_labels.extend(l.name for l in d.labels)
        self.assertEqual(len(all_labels),len(set(all_labels)))

    def test_exact_reference_owners(self):
        targets={r.target.split('::',1)[0] for d in self.docs for r in d.references if '::' in r.target}
        paths={module_id(Path(p)):p for b in self.books for p in b['chapters']+b.get('supplements',[])}
        docs=list(self.docs)
        for owner in sorted(targets-{d.id for d in self.docs}):
            self.assertIn(owner,paths)
            p=paths[owner];docs.append(parse_document((ROOT/p).read_text(encoding='utf-8'),p))
        owners=[Owner(d.id,l.name) for d in docs for l in d.labels]
        for d in self.docs:
            for r in d.references:
                with self.subTest(source=d.id,target=r.target):
                    result=resolve(d.id,r.target,owners)
                    self.assertIsNotNone(result.owner,result)
                    self.assertIn(result.status,{'resolved','external_resolved'})
                    if '::' in r.target:self.assertEqual(result.owner.occurrence_id,r.target)
                    else:self.assertTrue(result.owner.document_id.startswith('AP-'),result)

    def test_regression_coverage(self):
        regressions=sorted(p.name for p in (ROOT/'audits/commutative_algebra').glob('ap-*-regression.py'))
        self.assertEqual([x.split('-')[1] for x in regressions],['05','10','13']+[f'{i:02}' for i in range(23,41)])
