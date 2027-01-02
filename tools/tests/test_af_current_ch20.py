"""Finite models and structural checks for AF-20; not proof verification."""
from pathlib import Path
from itertools import product
import math, re, unittest

HERE=Path(__file__).resolve().parent
REPO=next(p for p in (HERE.parents[1],Path("/tmp/atlas-ci-repair"))
          if (p/"chapters/pl/functional_analysis").exists())
CH=REPO/"chapters/pl/functional_analysis"
NAME="20-kraty-banacha-i-porzadek.tex"
SOURCE=next(p for p in (HERE/NAME,CH/NAME) if p.exists())

class Chapter20(unittest.TestCase):
    def setUp(self):
        self.s=SOURCE.read_text(encoding="utf-8")

    def test_structure(self):
        labs=re.findall(r"\\label\{([^}]+)\}",self.s)
        self.assertEqual(len(labs),len(set(labs)))
        paths={p.name:p for p in CH.glob("*.tex") if p.name!=NAME and
               int(p.name[:2]) in (*range(1,20),26,27,28)}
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
        for label in ("thm:af20-band-projection","thm:af20-dual-lattice",
                      "prop:af20-order-continuity-lp","thm:af20-complexification",
                      "prop:af20-complex-dual"):
            self.assertIn(label,labs)

    def test_lattice_calculus(self):
        for x,y,z in product(range(-4,5),repeat=3):
            self.assertEqual(max(x,y)+z,max(x+z,y+z))
            self.assertEqual(2*max(x,y),x+y+abs(x-y))
            self.assertEqual(2*min(x,y),x+y-abs(x-y))
            self.assertLessEqual(abs(abs(x)-abs(y)),abs(x-y))
            self.assertEqual(max(x,0)-max(-x,0),x)
            self.assertEqual(min(max(x,0),max(-x,0)),0)

    def test_riesz_decomposition(self):
        for x,y in product(range(6),repeat=2):
            for z in range(x+y+1):
                a=min(z,x); b=z-a
                self.assertTrue(0<=a<=x and 0<=b<=y)

    def test_band_projection(self):
        for mask in product((0,1), repeat=4):
            for x in product(range(-2,3),repeat=4):
                b=[a*m for a,m in zip(x,mask)]
                r=[a-c for a,c in zip(x,b)]
                self.assertTrue(all(min(abs(a),abs(c))==0 for a,c in zip(b,r)))
                self.assertEqual(b,[a*m for a,m in zip(b,mask)])
                self.assertLessEqual(sum(map(abs,b)),sum(map(abs,x)))
                self.assertEqual(list(map(abs,b)),[abs(a)*m for a,m in zip(x,mask)])

    def test_dedekind_sup(self):
        for a,b,c in product(range(-4,5),repeat=3):
            self.assertEqual(max(a,b,c),a+max(0,b-a,c-a))

    def test_dual_modulus(self):
        for f in product(range(-3,4),repeat=3):
            for x in product(range(3),repeat=3):
                vals=[sum(a*b for a,b in zip(f,y)) for y in product(*(range(-v,v+1) for v in x))]
                vals_pos=[sum(a*b for a,b in zip(f,y)) for y in product(*(range(v+1) for v in x))]
                self.assertEqual(max(map(abs,vals)),sum(abs(a)*b for a,b in zip(f,x)))
                self.assertEqual(max(vals_pos),sum(max(a,0)*b for a,b in zip(f,x)))

    def test_order_unit(self):
        for x in product(range(-3,4),repeat=3):
            u=(1,2,3); t=max(abs(a)/b for a,b in zip(x,u))
            self.assertTrue(all(abs(a)<=t*b+1e-12 for a,b in zip(x,u)))
            self.assertLessEqual(sum(map(abs,x)),sum(u)*t+1e-12)

    def test_order_continuity_examples(self):
        for n in range(1,50):
            self.assertEqual(max(max(1-n*x/50,0) for x in range(51)),1)
            self.assertLessEqual(sum(2**(-k) for k in range(n,100)),2**(1-n))

    def test_complex_grid(self):
        for x,y in product(range(-3,4),repeat=2):
            last=0
            for n in range(2,8):
                m=max(x*math.cos(2*math.pi*k/2**n)-y*math.sin(2*math.pi*k/2**n) for k in range(2**n))
                self.assertLessEqual(last,m+1e-12)
                self.assertLessEqual(math.hypot(x,y)-m,2*math.pi*2**(-n)*(abs(x)+abs(y))+1e-12)
                self.assertGreaterEqual(m+1e-12,max(abs(x),abs(y)))
                last=m

    def test_complex_dual(self):
        f,g,x,y=2,-3,4,-1
        z=complex(x,y); F=complex(f,g)
        self.assertEqual(F*z,complex(f*x-g*y,g*x+f*y))

if __name__=="__main__":
    unittest.main()
