"""ASY source identity, scoped audit evidence and regression inventory."""
from pathlib import Path
import json,re,subprocess,sys,unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from check_math_standards import context_scan
from ani_surname_checks import masking_surnames

# Scoped editorial regression. The expressions below reflect previously
# observed defects, not a ban on proper names belonging to full concepts.
HEADING = re.compile(r"\\(?:chapter\*?|chaptermark|section|subsection|subsubsection)(?:\[([^]]+)\])?\{([^{}]+)\}|\\begin\{(?:twierdzenie|lemat|stwierdzenie|wniosek|definicja|przyklad|uwaga)\}\[([^]]+)\]")
BARE_HEADING = re.compile(r"^(?:Laplace[-–—]{1,2}Stieltjes|Wiener[-–—]{1,2}Ikehara|"
    r"Mellin|Bessel|Hankel|Airy|Gevrey|Darboux|Stirling|Hahn|Puiseux|Hardy)\b"
    r"|^(?:Odwrócenie Mellina|Przedłużenie Mellina|Przesunięcie konturu Mellina|Wersja Dirichleta|Przejście Airy['’]ego)\b",re.I)
MASKED_IN_TEXT = re.compile(r"\b(?:przez Fubiniego|stosujemy Fubiniego|stosując Fubiniego|"
    r"na mocy Cauchy['’]ego|jest Gevrey['’]ego|jest rzędu Gevrey['’]ego|"
    r"sumowalnoś(?:ć|ci|cią) Hahna|kiełków Hardiego|map[ay] rozwinięcia|"
    r"(?:definicji|rekurencji|zaniku|oszacowania|iloczyn|całki) Gamma|"
    r"(?:odwróceniu|odwrócenie|konwencji|wzór odwrotny) Fouriera|"
    r"momentu Laplace['’]a|promienia Laplace['’]a|osobliwością Borela|"
    r"płaszczyźnie\s+Borela|pochodnej Laplace['’]a|splotu transformat Eulera)\b",re.I)

def asy_masking(source):
    findings = [(m.group(), source.count('\n',0,m.start())+1) for m in MASKED_IN_TEXT.finditer(source)]
    for match in HEADING.finditer(source):
        for heading in match.groups():
            if heading and BARE_HEADING.search(heading.strip()):
                findings.append((heading,source.count('\n',0,match.start())+1))
    return findings

class ASYCompleteness(unittest.TestCase):
    def test_chapter_sources_and_global_evidence(self):
        book=next(b for b in json.loads((ROOT/'catalog/books.json').read_text(encoding='utf-8'))['books'] if b['id']=='asymptotic_analysis')
        audit=ROOT/'audits/asymptotic_analysis'
        global_matrix=json.loads((audit/'2027-01-01-ASY-globalna-macierz.json').read_text(encoding='utf-8'))
        rows={row['chapter']:row for row in global_matrix['chapters']}
        self.assertEqual(len(book['chapters']),25)
        self.assertEqual(set(rows),{f'ASY-{i:02}' for i in range(1,25)})
        self.assertEqual(global_matrix['references'],393)
        self.assertEqual(global_matrix['proofs'],186)
        self.assertEqual(global_matrix['examples'],58)
        for i,p in enumerate(book['chapters']):
            with self.subTest(chapter=i):
                file=ROOT/p
                source=file.read_text(encoding='utf-8')
                self.assertEqual(Path(p).name[:2],f'{i:02}')
                self.assertEqual(file.read_bytes(),(ROOT/'drafts/pl/asymptotic_analysis'/file.name).read_bytes())
                blob=subprocess.check_output(['git','hash-object',str(file)],cwd=ROOT,text=True).strip()
                if i==0:
                    self.assertEqual(source.count(r'\chapter*{'),1)
                    self.assertIn(blob,(audit/'2027-01-01-ASY-00-audyt.md').read_text(encoding='utf-8'))
                else:
                    self.assertEqual(len(re.findall(r'\\chapter(?:\[[^]]*\])?\{',source)),1)
                    self.assertGreater(source.count(r'\begin{proof}'),0)
                    row=rows[f'ASY-{i:02}']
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
                self.assertFalse(asy_masking(source), (p,asy_masking(source)))
                for heading in re.findall(r'\\(?:chapter|section|subsection|subsubsection)\*?\{([^}]+)\}',source):
                    self.assertNotRegex(heading,r'^(?:Frobenius|Hahn|Puiseux|Levi-Civita|Carlitz|Amice|Mahler|Strassmann)$')

    def test_eponym_regression(self):
        for bad in [r'\section{Laplace--Stieltjes i regularna zmienność}',
                    r'\chapter[Wiener--Ikehara i szeregi Dirichleta]{Twierdzenia tauberowskie}',
                    r'\begin{twierdzenie}[Odwrócenie Mellina]',
                    'Przez Fubiniego otrzymujemy', 'stosując Fubiniego',
                    "szereg jest Gevrey'ego rzędu 1", 'formalną sumowalnością Hahna',
                    'z definicji Gamma', 'płaszczyźnie\nBorela']:
            self.assertTrue(asy_masking(bad), bad)
        for good in [r"\section{Transformata Laplace'a--Stieltjesa i regularna zmienność}",
                     r'\section{Twierdzenie Wienera--Ikehary i szeregi Dirichleta}',
                     r'\begin{twierdzenie}[Wzór odwrotny dla transformaty Mellina]',
                     'Z twierdzenia Fubiniego wynika', "szereg Gevrey'ego rzędu 1",
                     'formalną sumowalnością szeregów w ciele Hahna',
                     'z definicji funkcji Gamma','w płaszczyźnie zmiennej transformaty Borela',
                     'M. Aschenbrenner i L. van den Dries']:
            self.assertFalse(asy_masking(good), good)

    def test_regression_coverage(self):
        files=sorted(int(re.search(r'asy-(\d{2})-regression.py',p.name)[1]) for p in (ROOT/'audits/asymptotic_analysis').glob('*-regression.py'))
        self.assertEqual(files,list(range(1,25)))

if __name__=='__main__':
    unittest.main()
