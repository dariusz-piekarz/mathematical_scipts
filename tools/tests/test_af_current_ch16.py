"""Structural and finite sanity checks for AF-16."""
from pathlib import Path
from fractions import Fraction as Q
import re
import unittest

HERE=Path(__file__).resolve().parent
REPO=next(p for p in (HERE.parents[1],Path("/tmp/atlas-ci-repair"))
          if (p/"chapters/pl/functional_analysis").exists())
SOURCE=next(p for p in (HERE/"16-slabo-zwarte-operatory-i-dunford-pettis.tex",
        REPO/"chapters/pl/functional_analysis/16-slabo-zwarte-operatory-i-dunford-pettis.tex")
        if p.exists())

class Chapter16(unittest.TestCase):
    def setUp(self):
        self.s=SOURCE.read_text(encoding="utf-8")

    def test_structure(self):
        labs=re.findall(r"\\label\{([^}]+)\}",self.s)
        self.assertEqual(len(labs),len(set(labs)))
        paths=[p for p in (REPO/"chapters/pl/functional_analysis").glob("*.tex")
               if p!=SOURCE and int(p.name[:2]) in (*range(1,16),26)]
        staging=HERE/"15-zwartosc-slaba-i-osiaganie-kresu.tex"
        if staging.exists(): paths.append(staging)
        existing=re.findall(r"\\label\{([^}]+)\}","\n".join(p.read_text(encoding="utf-8") for p in paths))
        self.assertFalse(set(labs)&set(existing))
        self.assertTrue(set(re.findall(r"\\ref\{([^}]+)\}",self.s))<=set(labs+existing))
        stack=[]
        for op,env in re.findall(r"\\(begin|end)\{([^}]+)\}",self.s):
            if op=="begin": stack.append(env)
            else: self.assertEqual(stack.pop(),env)
        self.assertFalse(stack)
        for label in ("thm:af16-gantmacher","lem:af16-l1-dual-sigma",
                      "thm:af16-dunford-pettis-compactness","thm:af16-dp-pairs",
                      "thm:af16-l1-dp-property","lem:af16-linfty-weak-null"):
            self.assertIn(label,labs)

    def test_gantmacher_pairing_model(self):
        A=[[1,2,-1],[0,3,4]]
        x=[2,1,-1];f=[1-2j,3+1j]
        Tx=[sum(a*b for a,b in zip(row,x)) for row in A]
        Tf=[sum(A[i][j]*f[i] for i in range(2)) for j in range(3)]
        self.assertEqual(sum(a*b for a,b in zip(f,Tx)),sum(a*b for a,b in zip(Tf,x)))
        self.assertIn(r"T''J_X=J_YT",self.s)

    def test_sliding_humps_disjoint_sets(self):
        A=[{0,1},{1,2},{2,3},{3,4}]
        E=[a-set().union(*A[i+1:]) for i,a in enumerate(A)]
        for i,a in enumerate(E):
            for b in E[i+1:]: self.assertFalse(a&b)
        self.assertIn(r"E_k=A_k\setminus\bigcup_{j>k}A_j",self.s)

    def test_signed_phase(self):
        for h in (1+2j,-2-3j,0,1,-1):
            t=h.conjugate()/abs(h) if h else 0
            self.assertAlmostEqual(abs(h*t-abs(h)),0)
        self.assertIn(r"\theta_n=\overline{h_n}/|h_n|",self.s)

    def test_concentration_and_escape(self):
        for n in range(1,40):
            self.assertEqual(n*Q(1,n),1)
            for j in range(n):
                self.assertEqual(max(0,n+1-max(n,j)),1)
        self.assertIn("Koncentracja i ucieczka masy",self.s)

    def test_sigma_finite_representation_contract(self):
        self.assertIn(r"g_{j+1}|_{\Omega_j}=g_j",self.s)
        self.assertIn(r"ME-18::thm:RN-complex-18",self.s)
        self.assertNotIn(r"ME-15::thm:dual-lp-15",self.s)

    def test_dp_convergence_bound(self):
        eps=Q(1,3)
        M=Q(5); C=Q(3); eta=eps/(4*C)
        leakage=eps/(4*M); small=eps/(4*M)
        self.assertLess(M*leakage+M*small+eta*C,eps)
        self.assertIn(r"\sigma(X',X'')",self.s)
        self.assertIn("nie tylko o topologię słabą z gwiazdką",self.s)

if __name__=="__main__":
    unittest.main()
