"""Full-source and exact audit identity gate for TCN-00 through TCN-42."""
from pathlib import Path
import json,re,subprocess,sys,unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from check_math_standards import context_scan
from ani_surname_checks import masking_surnames

class TCNCompleteness(unittest.TestCase):
    def test_chapter_sources(self):
        book=next(b for b in json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books'] if b['id']=='nonarchimedean_fields')
        self.assertEqual(len(book['chapters']),43)
        for i,p in enumerate(book['chapters']):
            with self.subTest(chapter=i):
                file=ROOT/p
                source=file.read_text(encoding='utf-8')
                self.assertEqual(Path(p).name[:2],f'{i:02}')
                self.assertEqual(file.read_bytes(),(ROOT/'drafts/pl/nonarchimedean_fields'/file.name).read_bytes())
                if i==0:
                    self.assertEqual(source.count(r'\chapter*{'),1)
                else:
                    self.assertEqual(len(re.findall(r'\\chapter(?:\[[^]]*\])?\{', source)),1)
                    self.assertGreater(source.count(r'\begin{proof}'),0)
                self.assertEqual(source.count(r'\begin{proof}'),source.count(r'\end{proof}'))
                self.assertFalse(re.search(r'(?<![\\A-Za-z])(?:qquad|quad)\b',source))
                self.assertFalse(re.search(r'\\begin\{(?:zadanie|exercise|problem|cwiczenie)\}',source))
                self.assertFalse(context_scan(source,p))
                self.assertFalse(masking_surnames(source))
                reports=list((ROOT/'audits/nonarchimedean_fields').glob(f'*-TCN-{i:02}-*'))
                blob=subprocess.check_output(['git','hash-object',str(file)],cwd=ROOT,text=True).strip()
                self.assertTrue(any(blob in r.read_text(encoding='utf-8') for r in reports),(i,blob))
    def test_explicit_mathematical_names(self):
        # The owner requires the name of the mathematical object, not just
        # a surname. Focus this gate on heading shorthand and known defects.
        forbidden = (
            r'\\(?:section|subsection|chapter)\*?(?:\[[^]]*\])?\{\s*(?:Frobenius|Lubin--Tate|Levi-Civity)(?=\s|[,}])',
            r'\\chapter\[\s*(?:Frobenius|Lubin--Tate|Levi-Civity)(?=\s|[,\]])',
            r'\[(?:Obraz Frobeniusa|Własności konstrukcji Witta|Domkniętość algebraiczna Levi-Civity|Realizacja Levi-Civity|Postać nośników Levi-Civity|Przewodniki poziomów Lubina--Tate)',
            r'(?m)^Frobenius (?=jest|\$)',
            r'jako Frobenius\.',
            r'injektywności Frobeniusa',
            r'skończonych Laurentów',
        )
        for path in (ROOT/'chapters/pl/nonarchimedean_fields').glob('*.tex'):
            content = path.read_text(encoding='utf-8')
            for pattern in forbidden:
                with self.subTest(path=path.name, pattern=pattern):
                    self.assertIsNone(re.search(pattern, content))

    def test_revised_dependency_matrix(self):
        matrix=json.loads((ROOT/'audits/nonarchimedean_fields/2027-01-02-TCN-globalna-macierz.json').read_text(encoding='utf-8'))
        self.assertEqual(len(matrix['chapters']),43)
        for chapter,row in matrix['chapters'].items():
            with self.subTest(chapter=chapter):
                source=ROOT/row['path']
                actual=subprocess.check_output(['git','hash-object',str(source)],cwd=ROOT,text=True).strip()
                self.assertEqual(actual,row['blob'])
                self.assertEqual(source.read_text(encoding='utf-8').count(r'\begin{proof}'),row['proofs'])
                local=json.loads((ROOT/row['local_matrix']).read_text(encoding='utf-8'))
                self.assertEqual(local['blob'],row['blob'])
                self.assertEqual(len(local['references']),row['references'])
        for key in ('units','proofs','examples','labels','references','internal_references','external_references'):
            self.assertEqual(sum(r[key] for r in matrix['chapters'].values()),matrix['totals'][key])

    def test_regression_coverage(self):
        files=sorted(int(re.search(r'(?:tcn|TCN-)([0-9]{2})-regression.py', p.name)[1]) for p in (ROOT/'audits/nonarchimedean_fields').glob('*-regression.py'))
        self.assertEqual([f'{x:02}' for x in files],[f'{i:02}' for i in range(1,43)])

if __name__=='__main__':
    unittest.main()
