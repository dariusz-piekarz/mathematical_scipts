"""ANI3 canonical source identities, order, exact reference owners and preview."""
import collections
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'application'))
from backend.latex_parser import parse_document, module_id
from backend.label_registry import Owner, resolve
from backend.generator import MODULE_ID, PROJECT_TEMPLATE_KEYS


class NonarchimedeanAnalysisIIIIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.books = json.loads((ROOT / 'catalog/books.json').read_text(encoding='utf-8'))['books']
        cls.book = next(b for b in cls.books if b['id'] == 'nonarchimedean_analysis_iii')
        cls.docs = [parse_document((ROOT / p).read_text(encoding='utf-8'), p) for p in cls.book['chapters']]

    def test_book_order_and_template(self):
        master = (ROOT / self.book['entrypoint']).read_text(encoding='utf-8')
        self.assertEqual(len(self.book['chapters']), 49)
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./(chapters/pl/[^{}]+)\}", master), self.book['chapters'])
        self.assertEqual(sorted(self.book['chapters']), sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / 'chapters/pl/nonarchimedean_analysis_iii').glob('*.tex')))
        self.assertEqual((ROOT / 'application/config/preambles/ANI3.tex').read_text(encoding='utf-8').strip(), master.split(r'\begin{document}', 1)[0].strip())
        self.assertEqual(PROJECT_TEMPLATE_KEYS['ANI3'], 'ANI3')
        self.assertIn(r'\hypersetup{pageanchor=false}'+'\n'+r'\maketitle'+'\n'+r'\clearpage'+'\n'+r'\hypersetup{pageanchor=true}', master)

    def test_identities(self):
        labels=[]
        for i, d in enumerate(self.docs):
            with self.subTest(chapter=i):
                self.assertEqual(d.id, f'ANI3-{i:02}')
                self.assertEqual(d.domain, 'analiza niearchimedesowska III')
                self.assertIsNotNone(MODULE_ID.fullmatch(d.id))
                self.assertFalse(d.warnings, d.warnings)
                labels.extend(l.name for l in d.labels)
        self.assertEqual(len(labels), len(set(labels)))

    def test_reference_owners(self):
        self.assertEqual(sum(len(d.references) for d in self.docs),1448)
        qualified = {r.target.split('::', 1)[0] for d in self.docs for r in d.references if '::' in r.target}
        paths = {module_id(Path(p)):p for b in self.books for p in b['chapters']+b.get('supplements',[])}
        docs = list(self.docs)
        for owner in sorted(qualified - {d.id for d in self.docs}):
            self.assertIn(owner, paths)
            p=paths[owner]
            docs.append(parse_document((ROOT/p).read_text(encoding='utf-8'), p))
        owners=[Owner(d.id,l.name) for d in docs for l in d.labels]
        for d in self.docs:
            for r in d.references:
                with self.subTest(source=d.id, target=r.target):
                    result=resolve(d.id,r.target,owners)
                    self.assertIsNotNone(result.owner,result)
                    self.assertIn(result.status,{'resolved','external_resolved'})
                    if '::' in r.target:
                        self.assertEqual(result.owner.occurrence_id,r.target)
                    else:
                        self.assertTrue(result.owner.document_id.startswith('ANI3-'),result)
