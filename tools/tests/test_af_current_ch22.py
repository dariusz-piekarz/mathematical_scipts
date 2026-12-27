"""Finite models/structural checks, not a substitute for proof audit."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import math,re,unittest

HERE=Path(__file__).resolve().parent
REPO=next(p for p in (HERE.parents[1],Path("/tmp/atlas-ci-repair"))
          if (p/"chapters/pl/functional_analysis").exists())
CH=REPO/"chapters/pl/functional_analysis"
NAME="22-typ-i-kotyp-przestrzeni-banacha.tex"
SOURCE=next(p for p in (HERE/NAME,CH/NAME) if p.exists())

def norm(x,p):
    return sum(abs(a)**p for a in x)**(1/p) if p!=math.inf else max(map(abs,x),default=0)

def R(xs,p,a):
    n=len(xs);d=len(xs[0])
    return (sum(norm([sum(e[j]*xs[j][k] for j in range(n)) for k in range(d)],p)**a
                for e in product((-1,1),repeat=n))/2**n)**(1/a)

class Chapter22(unittest.TestCase):
    def setUp(self):
        self.s=SOURCE.read_text(encoding="utf-8")

    def test_structure(self):
        labs=re.findall(r"\\label\{([^}]+)\}",self.s)
        self.assertEqual(len(labs),len(set(labs)))
        paths={p.name:p for p in CH.glob("*.tex") if p.name!=NAME and
               int(p.name[:2]) in (*range(1,22),26,27,28)}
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
        for label in ("thm:af22-kahane","lem:af22-hypercontractivity",
                      "thm:af22-lp-type-cotype","thm:af22-dual-type-cotype",
                      "cor:af22-distortion","ex:af22-cotype-quotient"):
            self.assertIn(label,labs)

    def test_qualified_refs(self):
        p=next((REPO/"chapters/pl/harmonic_analysis").glob("23-*.tex"))
        for ident,label in re.findall(r"\\atlasref\{([^:]+)::([^}]+)\}",self.s):
            self.assertEqual(ident,"HA-23")
            self.assertIn(r"\label{"+label+"}",p.read_text())

    def test_two_point_coefficients(self):
        for m in range(1,41):
            for k in range(m+1):
                self.assertLessEqual(math.comb(2*m,2*k),math.comb(m,k)*(2*m-1)**k)
        for m in range(1,6):
            rho=1/math.sqrt(2*m-1)
            for a,b in product(range(-4,5),repeat=2):
                self.assertLessEqual((abs(a+rho*b)**(2*m)+abs(a-rho*b)**(2*m))/2,
                                     (a*a+b*b)**m+1e-5)

    def test_hypercontractivity(self):
        omega=list(product((-1,1),repeat=3))
        for m in (1,2,3):
            rho=1/math.sqrt(2*m-1)
            eta_weights=[math.prod((1+rho*z)/2 for z in e) for e in omega]
            for f in (dict(zip(omega,vals)) for vals in ([1,-2,3,-4,5,-6,7,-8],
                        [1,0,0,0,0,0,0,0],[1,1,1,1,1,1,1,1])):
                noise=[sum(w*f[tuple(x*y for x,y in zip(o,e))] for w,e in zip(eta_weights,omega))
                       for o in omega]
                self.assertLessEqual((sum(abs(x)**(2*m) for x in noise)/8)**(1/(2*m)),
                                     (sum(x*x for x in f.values())/8)**.5+1e-12)

    def test_kahane_moments(self):
        for p in (1,2,3,math.inf):
            for xs in ([(1,2),(-2,1),(3,0)],[(1,0),(0,1),(1,1)],[(1,-1j),(2j,1),(-1,2)]):
                r2=R(xs,p,2)
                for m in (1,2,3,4):
                    self.assertLessEqual(R(xs,p,2*m),math.sqrt(2*m-1)*r2+1e-12)
                for a in (.5,1,2,4):
                    self.assertLessEqual(r2,math.sqrt(2)*36**(1/a)*R(xs,p,a)+1e-12)

    def test_hilbert_exact(self):
        for x in product(range(-2,3),repeat=4):
            xs=[x[:2],x[2:]]
            self.assertAlmostEqual(R(xs,2,2)**2,sum(a*a for a in x))

    def test_mixed_norm(self):
        for s in (1,1.5,2,3,4):
            for data in product(range(3),repeat=6):
                xs=[data[:2],data[2:4],data[4:]]
                Qs=norm([math.sqrt(sum(v[k]**2 for v in xs)) for k in range(2)],s)
                a=norm([norm(x,s) for x in xs],min(s,2))
                b=norm([norm(x,s) for x in xs],max(s,2))
                self.assertLessEqual(b,Qs+1e-10)
                self.assertLessEqual(Qs,a+1e-10)

    def test_linf_sign_cube(self):
        for n in range(1,9):
            omega=list(product((-1,1),repeat=n))
            for eps in omega:
                self.assertEqual(max(abs(sum(a*b for a,b in zip(w,eps))) for w in omega),n)

    def test_duality_weights(self):
        for p in (1.2,1.5,2):
            pp=p/(p-1)
            for x in product(range(1,4),repeat=3):
                B=norm(x,pp);alphas=[(a/B)**(pp-1) for a in x]
                self.assertAlmostEqual(sum(a**p for a in alphas),1)
                self.assertAlmostEqual(sum(a*b for a,b in zip(alphas,x)),B)

    def test_hilbert_distortion(self):
        for n in range(1,15):
            for s in (1,1.5,2,3,math.inf):
                d=n**abs(1/s-1/2)
                a,b=norm([1]*n,2),norm([1]*n,s)
                self.assertAlmostEqual(max(a/b,b/a),d)

if __name__=="__main__":
    unittest.main()
