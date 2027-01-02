"""Finite models and reference/structure checks for AF-21."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import math, re, unittest

HERE=Path(__file__).resolve().parent
REPO=next(p for p in (HERE.parents[1],Path("/tmp/atlas-ci-repair"))
          if (p/"chapters/pl/functional_analysis").exists())
CH=REPO/"chapters/pl/functional_analysis"
NAME="21-operatory-dodatnie-i-twierdzenie-kreina-rutmana.tex"
SOURCE=next(p for p in (HERE/NAME,CH/NAME) if p.exists())

def mul(A,x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]

class Chapter21(unittest.TestCase):
    def setUp(self):
        self.s=SOURCE.read_text(encoding="utf-8")

    def test_structure(self):
        labs=re.findall(r"\\label\{([^}]+)\}",self.s)
        self.assertEqual(len(labs),len(set(labs)))
        paths={p.name:p for p in CH.glob("*.tex") if p.name!=NAME and
               int(p.name[:2]) in (*range(1,21),26,27,28)}
        paths.update({p.name:p for p in HERE.glob("*.tex") if p.name!=NAME and
                      not p.stem.endswith("-local")})
        existing=re.findall(r"\\label\{([^}]+)\}","\n".join(p.read_text() for p in paths.values()))
        self.assertFalse(set(labs)&set(existing))
        self.assertTrue(set(re.findall(r"\\ref\{([^}]+)\}",self.s))<=set(labs+existing))
        stack=[]
        for op,env in re.findall(r"\\(begin|end)\{([^}]+)\}",self.s):
            if op=="begin": stack.append(env)
            else: self.assertEqual(stack.pop(),env)
        self.assertFalse(stack)
        for label in ("thm:af21-riesz-kantorovich","thm:af21-regular-norm",
                      "thm:af21-krein-rutman","thm:af21-strong-krein-rutman",
                      "cor:af21-positive-power","ex:af21-not-regular"):
            self.assertIn(label,labs)

    def test_qualified_refs(self):
        owners={"OP":"operator_theory","AM2":"mathematical_analysis_ii"}
        for ident,label in re.findall(r"\\atlasref\{([^:]+)::([^}]+)\}",self.s):
            script,num=ident.split("-")
            p=next((REPO/"chapters/pl"/owners[script]).glob(num+"-*.tex"))
            self.assertIn(r"\label{"+label+"}",p.read_text())

    def test_positive_modulus(self):
        for a,b,c,d in product(range(3),repeat=4):
            A=[[a,b],[c,d]]
            for x in product(range(-2,3),repeat=2):
                self.assertTrue(all(abs(v)<=w for v,w in zip(mul(A,x),mul(A,list(map(abs,x))))))

    def test_operator_riesz_kantorovich(self):
        for a,b,c,d in product(range(-2,3),repeat=4):
            A=[[a,b],[c,d]]
            for u,v in product(range(3),repeat=2):
                x=[u,v]
                ans=[mul(A,y) for y in product(range(-u,u+1),range(-v,v+1))]
                self.assertEqual([max(y[i] for y in ans) for i in range(2)],
                                 mul([list(map(abs,row)) for row in A],x))
                ans=[mul(A,y) for y in product(range(u+1),range(v+1))]
                self.assertEqual([max(y[i] for y in ans) for i in range(2)],
                                 mul([[max(a,0) for a in row] for row in A],x))

    def test_hadamard_nonregular(self):
        H=[[1]]
        for j in range(1,7):
            H=[r+r for r in H]+[r+[-a for a in r] for r in H]
            N=2**j
            self.assertEqual(len(H),N)
            self.assertTrue(all(sum(a*b for a,b in zip(H[i],H[k]))==(N if i==k else 0)
                                for i in range(N) for k in range(N)))
            z=[1/math.sqrt(N)]*N
            self.assertAlmostEqual(mul([[abs(a)/math.sqrt(N) for a in r] for r in H],z)[0],1)

    def test_positive_resolvent(self):
        # diagonal and triangular positive finite models
        for a,b,c in product(range(4),repeat=3):
            lam=Q(max(a,c)+1)
            R=[[1/(lam-a),Q(b)/((lam-a)*(lam-c))],[Q(0),1/(lam-c)]]
            M=[[lam-a,-b],[0,lam-c]]
            self.assertTrue(all(x>=0 for r in R for x in r))
            self.assertEqual([mul(M,[R[0][i],R[1][i]]) for i in range(2)],[[1,0],[0,1]])

    def test_power_convergence(self):
        for n in range(1,30):
            # exact spectral decomposition for A=[[2,1],[1,2]]
            c=Q(3**n+1,2); d=Q(3**n-1,2)
            self.assertEqual(c/Q(3**n)-Q(1,2),Q(1,2*3**n))
            self.assertEqual(d/Q(3**n)-Q(1,2),-Q(1,2*3**n))

    def test_weak_vs_strong_positivity(self):
        for n in range(1,20):
            self.assertEqual(mul([[0,1],[1,0]],[1,0]),[0,1])
            self.assertTrue(all(a>0 for a in mul([[2,1],[1,2]],[n,0])))

    def test_complex_modulus_bound(self):
        A=[[1,2],[3,4]]
        for a,b,c,d in product(range(-2,3),repeat=4):
            z=[complex(a,b),complex(c,d)]
            self.assertTrue(all(abs(w)<=v+1e-12 for w,v in zip(mul(A,z),mul(A,list(map(abs,z))))))

    def test_zero_spectral_radius_bound(self):
        vals=[math.factorial(n)**(-1/n) for n in range(1,86)]
        self.assertTrue(all(a>b for a,b in zip(vals,vals[1:])))

if __name__=="__main__":
    unittest.main()
