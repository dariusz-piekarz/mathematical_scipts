"""Structural and finite models for the prospective AF-18."""
from pathlib import Path
from fractions import Fraction as Q
import itertools, math, re, unittest

HERE=Path(__file__).resolve().parent
REPO=next(p for p in (HERE.parents[1],Path("/tmp/atlas-ci-repair"))
          if (p/"chapters/pl/functional_analysis").exists())
SOURCE=next(p for p in (HERE/"18-podprzestrzenie-dopelnialne-i-ciagi-bazowe.tex",
        REPO/"chapters/pl/functional_analysis/18-podprzestrzenie-dopelnialne-i-ciagi-bazowe.tex")
        if p.exists())

class Chapter18(unittest.TestCase):
    def setUp(self):
        self.s=SOURCE.read_text(encoding="utf-8")

    def test_structure(self):
        labs=re.findall(r"\\label\{([^}]+)\}",self.s)
        self.assertEqual(len(labs),len(set(labs)))
        paths=[p for p in (REPO/"chapters/pl/functional_analysis").glob("*.tex")
               if p!=SOURCE and int(p.name[:2]) in (*range(1,18),26,27)]
        for name in ("15-zwartosc-slaba-i-osiaganie-kresu.tex","16-slabo-zwarte-operatory-i-dunford-pettis.tex"):
            if (HERE/name).exists(): paths.append(HERE/name)
        existing=re.findall(r"\\label\{([^}]+)\}","\n".join(p.read_text(encoding="utf-8") for p in paths))
        self.assertFalse(set(labs)&set(existing))
        self.assertTrue(set(re.findall(r"\\ref\{([^}]+)\}",self.s))<=set(labs+existing))
        stack=[]
        for op,env in re.findall(r"\\(begin|end)\{([^}]+)\}",self.s):
            if op=="begin": stack.append(env)
            else: self.assertEqual(stack.pop(),env)
        self.assertFalse(stack)
        for label in ("thm:af18-small-perturbation","thm:af18-bessaga-pelczynski",
                      "thm:af18-basic-existence","lem:af18-open-ramsey",
                      "lem:af18-two-discs","thm:af18-rosenthal"):
            self.assertIn(label,labs)

    def test_block_projection(self):
        # normalized disjoint blocks in l1, coordinate norming maps
        for a,b,c,d in itertools.product(range(-2,3),repeat=4):
            x=(a,b,c,d)
            y=(Q(a+b,2),Q(a+b,2),Q(c-d,2),Q(d-c,2))
            self.assertLessEqual(sum(map(abs,y)),sum(map(abs,x)))
            z=(Q(y[0]+y[1],2),Q(y[0]+y[1],2),Q(y[2]-y[3],2),Q(y[3]-y[2],2))
            self.assertEqual(y,z)
        self.assertIn(r"P^2=P",self.s)

    def test_geometric_basis_constants(self):
        for j in range(1,100):
            eta=Q(1,2**(j+4))
            self.assertLess(eta,1)
        self.assertIn(r"(1-\eta_j)^{-1}",self.s)
        self.assertIn(r"|a|\ge2\|x\|",self.s)

    def test_perturbation_distortion(self):
        for eps in (Q(1,10),Q(1,2),Q(1),Q(2)):
            d=eps/(2+eps)/2
            self.assertLess((1+d)/(1-d),1+eps)
        self.assertIn(r"(1-\delta)\|x\|",self.s)

    def test_parity_padding(self):
        # Exhaust all finite assignments in the subsequence of every third index.
        for n in range(1,9):
            chosen=[3*k-1 for k in range(1,n+1)]
            for bits in itertools.product((0,1),repeat=n):
                arr=[]
                for k,parity in zip(chosen,bits):
                    if (len(arr)+1)%2!=parity:
                        filler=(arr[-1] if arr else 0)+1
                        self.assertLess(filler,k)
                        arr.append(filler)
                    arr.append(k)
                    self.assertEqual(len(arr)%2,parity)
                self.assertEqual(arr,sorted(set(arr)))

    def test_complex_quadrant_lower_bound(self):
        vals=(1+1j,-1+1j,-1-1j,1-1j,1,-1,1j,-1j)
        for seq in itertools.product(vals,repeat=3):
            quadrants={}
            for z in seq:
                key=(z.real>=0,z.imag>=0)
                quadrants.setdefault(key,[]).append(z)
            I=max(quadrants.values(),key=lambda z:sum(map(abs,z)))
            self.assertGreaterEqual(abs(sum(I))+1e-12,sum(map(abs,seq))/8)
        eps=Q(1);r=eps/64
        self.assertGreaterEqual((eps-2*r)/8-2*r,eps/16)
        self.assertIn(r"\frac{\varepsilon}{16}A",self.s)

    def test_c0_nonseparability_witness(self):
        points=list(itertools.product((0,1), repeat=5))
        for a,b in itertools.combinations(points,2):
            self.assertEqual(max(abs(x-y) for x,y in zip(a,b)),1)
        self.assertIn("ex:af18-c0-no-l1",self.s)
        self.assertIn("ex:af18-pair-projection",self.s)

    def test_rosenthal_two_evaluations(self):
        # Exact centre case: differences are nonzero only on selected indices.
        alpha=[1+2j,-2-1j,3+1j,-1+4j]
        indexes=[0,2,3]
        a=1-1j;b=3+2j
        z1=[b if k in indexes else a for k in range(len(alpha))]
        z2=[a]*len(alpha)
        self.assertAlmostEqual(abs(sum(c*(v-w) for c,v,w in zip(alpha,z1,z2))-
                                  (b-a)*sum(alpha[k] for k in indexes)),0)
        self.assertIn("żaden dalszy podciąg",self.s)

if __name__=="__main__":
    unittest.main()
