"""Global source gate for the completed AWY book (no other book changes)."""
from pathlib import Path
from collections import Counter
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
DIR=ROOT/'chapters/pl/convex_analysis'
class AWYGlobalSource(unittest.TestCase):
    def test_structure_and_polish(self):
        files=sorted(DIR.glob('*.tex'))
        self.assertEqual(len(files),29)
        s='\n'.join(p.read_text() for p in files)
        self.assertEqual([p.name[:2] for p in files],[f'{n:02}' for n in range(1,30)])
        labels=Counter(re.findall(r'\\label\{([^{}]+)\}',s))
        self.assertTrue(all(v==1 for v in labels.values()))
        self.assertFalse(set(re.findall(r'\\ref\{([^{}]+)\}',s))-set(labels))
        self.assertNotRegex(s,r'\\(?:q?quad|b?sqcup)[A-Za-z]')
        self.assertNotRegex(s,r'(?i)tożsamoś|\bpolary\b|niesmooth|niessmooth|niewyrodzon|indukujemy po|indukcja po|\b(?:w|na|do|z) (?:Banachu|Hilbercie)\b')
    def test_integral_annotations(self):
        count=0
        start=re.compile(r'\\(?:int|iint|iiint|oint)(?![A-Za-z])')
        # Differential forms in these scopes: Riemann dt/ds (including \mathrm dt),
        # Lebesgue/Bochner measure at the explicit variable.
        measure=re.compile(r'\\,\s*(?:\\mathrm\s*d\s*)?(?:d[ts]\b|[ts]\b|\\(?:mu|lambda|mathbb|nu)|P_2)')
        for p in sorted(DIR.glob('*.tex')):
            s=p.read_text();markers=list(start.finditer(s));count+=len(markers)
            for i,m in enumerate(markers):
                end=min(m.end()+300,markers[i+1].start() if i+1<len(markers) else len(s))
                fragment=s[m.end():end]
                self.assertTrue(fragment.lstrip().startswith('_'),(p.name,fragment))
                self.assertIsNotNone(measure.search(fragment),(p.name,fragment))
        self.assertEqual(count,89)
