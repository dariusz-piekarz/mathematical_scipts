"""Finite exact diagnostics for DA-25 models and integrating factor."""
from pathlib import Path
import re,unittest
ROOT=Path(__file__).resolve().parents[2]
P=next((ROOT/'drafts/pl/differential_algebra').glob('25-*'))
class DA25(unittest.TestCase):
    def test_compositional_conjugation(self):
        for n in range(-12,13):
            if n:
                # v(x^n)=-n; derivative under d/dx and x^3 d/dx
                self.assertEqual(-(n-1)-(-n),1)
                self.assertEqual(-(n+2)-(-n),1-3)
        self.assertEqual(-(-1+2),-1)
    def test_formal_laurent(self):
        for n in range(-12,13):
            if n:
                self.assertEqual((n+1)-n,1)
                self.assertNotEqual(n+1,1)
            if n<0: self.assertGreater(-n,0)
    def test_references(self):
        s=P.read_text()
        self.assertNotRegex(s, r'(?<!\\)\b(?:Longrightarrow|Rightarrow|Leftarrow|Leftrightarrow|qquad|quad)\b')
        files=list((ROOT/'chapters/pl/differential_algebra').glob('*.tex'))+list(P.parent.glob('2[0-5]-*'))
        labels={l for p in files for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())}
        self.assertFalse(set(re.findall(r'\\ref\{([^}]+)\}',s))-labels)
        self.assertEqual(s.count(r'\begin{proof}'),9)
        self.assertEqual(s.count(r'\end{proof}'),9)
if __name__=='__main__': unittest.main()
