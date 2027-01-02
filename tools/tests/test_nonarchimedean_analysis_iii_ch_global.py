"""ANI3 source identity, scoped audit evidence and regression inventory."""
from pathlib import Path
import json,re,subprocess,sys,unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from check_math_standards import context_scan
from ani_surname_checks import masking_surnames

class ANI3Completeness(unittest.TestCase):
    def test_chapter_sources_and_global_evidence(self):
        book=next(b for b in json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books'] if b['id']=='nonarchimedean_analysis_iii')
        audit=ROOT/'audits/nonarchimedean_analysis_iii'
        global_matrix=json.loads((audit/'2027-01-02-ANI3-globalna-macierz.json').read_text(encoding='utf-8'))
        rows=global_matrix['chapters']
        self.assertEqual(len(book['chapters']),51)
        self.assertEqual(set(rows),{f'ANI3-{i:02}' for i in range(0,51)})
        self.assertEqual(global_matrix['totals']['references'],1618)
        self.assertEqual(global_matrix['totals']['proofs'],643)
        self.assertEqual(global_matrix['totals']['examples'],127)
        for key in ('units','proofs','examples','labels','references','internal_references','external_references'):
            self.assertEqual(sum(r[key] for r in rows.values()),global_matrix['totals'][key])
        for i,p in enumerate(book['chapters']):
            with self.subTest(chapter=i):
                file=ROOT/p
                source=file.read_text(encoding='utf-8')
                self.assertEqual(Path(p).name[:2],f'{i:02}')
                self.assertEqual(file.read_bytes(),(ROOT/'drafts/pl/nonarchimedean_analysis_iii'/file.name).read_bytes())
                blob=subprocess.check_output(['git','hash-object',str(file)],cwd=ROOT,text=True).strip()
                self.assertEqual(rows[f'ANI3-{i:02}']['blob'],blob)
                local=json.loads((ROOT/rows[f'ANI3-{i:02}']['local_matrix']).read_text(encoding='utf-8'))
                self.assertEqual(local['blob'],blob)
                self.assertIn(blob,(audit/f'2027-01-02-ANI3-sceptyczny-{i:02}.md').read_text(encoding='utf-8'))
                self.assertEqual(len(local['references']),rows[f'ANI3-{i:02}']['references'])
                if i==0:
                    self.assertEqual(source.count(r'\chapter*{'),1)
                    self.assertIn(blob,(audit/'2027-01-02-ANI3-sceptyczny-00.md').read_text(encoding='utf-8'))
                else:
                    self.assertEqual(len(re.findall(r'\\chapter(?:\[[^]]*\])?\{',source)),1)
                    self.assertGreater(source.count(r'\begin{proof}'),0)
                    row=rows[f'ANI3-{i:02}']
                    self.assertEqual(row['blob'],blob)
                    self.assertEqual(row['proofs'],source.count(r'\begin{proof}'))
                    self.assertEqual(row['examples'],source.count(r'\begin{przyklad}'))
                    for dependency,expected in row['dependencies'].items():
                        self.assertEqual(subprocess.check_output(['git','hash-object',dependency],cwd=ROOT,text=True).strip(),expected,dependency)
                self.assertEqual(source.count(r'\begin{proof}'),source.count(r'\end{proof}'))
                self.assertFalse(re.search(r'(?<![\\A-Za-z])(?:qquad|quad)\b',source))
                self.assertFalse(re.search(r'\\begin\{(?:zadanie|exercise|problem|cwiczenie)\}',source))
                self.assertFalse(context_scan(source,p))
                self.assertFalse(masking_surnames(source), p)
                for heading in re.findall(r'\\(?:chapter|section|subsection|subsubsection)\*?\{([^}]+)\}',source):
                    self.assertNotRegex(heading,r'^(?:Frobenius|Hahn|Puiseux|Levi-Civita|Carlitz|Amice|Mahler|Strassmann)$')

    def test_regression_coverage(self):
        files=sorted(int(re.search(r'ani3-(\d{2})-regression.py',p.name)[1]) for p in (ROOT/'audits/nonarchimedean_analysis_iii').glob('*-regression.py'))
        self.assertEqual(files,list(range(1,51)))

if __name__=='__main__':
    unittest.main()
