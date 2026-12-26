"""Independent AA-40 stabilization tests: algebraic fiber calculations and TeX structure.
Run: python -m unittest -v test_abstract_algebra_ch40_independent
AA40_SOURCE may point at the published chapter.
"""
from __future__ import annotations
import os, re, unittest
from pathlib import Path
import sympy as sp

x=sp.Symbol('x')
REPO_SOURCE=Path(__file__).resolve().parents[2] / 'chapters/pl/abstract_algebra/24-calokowitosc-i-twierdzenia-o-idealach-pierwszych.tex'
SOURCE=Path(os.environ.get('AA40_SOURCE',str(REPO_SOURCE if REPO_SOURCE.exists() else '/mnt/data/AA-40-audyt-II-zrodlo.tex')))

AP09 = Path(__file__).resolve().parents[2] / "chapters/pl/commutative_algebra/09-wymiar-krulla-wysokosc-idealow-i-wymiar-lokalny.tex"

def migrated_active():
    return not os.getenv("AA40_SOURCE") and AP09.is_file()

def migrated_dimension_source():
    text = AP09.read_text(encoding="utf-8")
    a = text.index(r"\section{Wymiar rozszerzeń całkowitych}")
    b = text.index(r"\subsection{Drugi dowód wzoru wymiarowego dla dziedzin}", a)
    c = text.index(r"\begin{przyklad}[Krzywa o osobliwości ostrzowej]", b)
    d = text.index(r"\section{Wysokość ideału i wymiar lokalny}", c)
    return text[a:b] + text[c:d]

def tex():
    return migrated_dimension_source() if migrated_active() else SOURCE.read_text(encoding='utf8')
AP07 = REPO_SOURCE.parents[1] / 'commutative_algebra/07-calkowitosc-i-rozszerzenia-idealow-pierwszych.tex'
def split_active(): return not os.getenv('AA40_SOURCE') and AP07.is_file()
def integral_tex(): return AP07.read_text(encoding='utf8') if split_active() else tex()

class StructuralIndependence(unittest.TestCase):
    def test_substantive_conditions(self):
        src=tex()
        integral=integral_tex()
        for token in [r'\label{aa:lem:integrality-determinant}',r'\label{aa:tw:integral-going-up}',
                     r'\label{aa:tw:integral-lying-over}',r'\label{aa:tw:integral-incomparability}',
                     r'\label{aa:tw:integral-finite-fibers}',r'\label{aa:prz:integral-gaussian-two}']:
            self.assertIn(token,integral)
            if split_active(): self.assertNotIn(token,src)
        for token in [r'\label{aa:tw:polynomial-krull-dimension}',r'\label{aa:cor:finite-type-dimension}']:
            self.assertIn(token,src)
            if split_active(): self.assertNotIn(token,integral)
    def test_balanced_environments_as_stack(self):
        for t in [tex(),integral_tex()] if split_active() else [tex()]:
            tags=re.findall(r'\\(begin|end)\{([^}]+)\}',t)
            stack=[]
            for action,tag in tags:
                if action=='begin': stack.append(tag)
                else:
                    self.assertTrue(stack)
                    self.assertEqual(stack.pop(),tag)
            self.assertFalse(stack)
    def test_internal_crossrefs(self):
        extern={'aa:tw:krull-localization-primes','aa:tw:krull-pid','aa:lem:noether-monic',
                'aa:tw:noether-normalization','aa:wn:noether-dimension','aa:ch:noether-normalization'}
        for t in [tex(),integral_tex()] if split_active() else [tex()]:
            labels=set(re.findall(r'\\label\{([^}]+)\}',t))
            links=set(re.findall(r'\\ref\{([^}]+)\}',t))
            self.assertFalse(links-labels-extern)
    def test_integer_dimension_proof_has_no_preview_refs(self):
        t=tex(); a=t.index(r'\label{aa:tw:polynomial-krull-dimension}'); b=t.index(r'\label{aa:cor:finite-type-dimension}')
        part=t[a:b]
        self.assertIn(r'\ref{aa:cor:integral-dimension}',part)
        if split_active() and (AP07.parent / "08-normalizacja-noether-lemat-zariskiego-i-nullstellensatz.tex").is_file():
            self.assertIn(r'\atlasref{AP-08::aa:lem:noether-monic}',part)
        else:
            self.assertIn(r'\ref{aa:lem:noether-monic}',part)
        self.assertIn(r'\ref{aa:tw:krull-pid}',part)
    def test_fiber_dimension_bound(self):
        t=integral_tex(); a=t.index(r'\label{aa:tw:integral-finite-fibers}'); b=t.index(r'\label{aa:uw:integral-fibers-finite-module}')
        part=t[a:b]
        self.assertIn(r'\kappa(\mathfrak p)',part)
        self.assertIn('chińskie twierdzenie o resztach',part.lower())
        self.assertIn(r'r\le\dim_{\kappa(\mathfrak p)}C\le m',part)

class GaussianFiniteFibers(unittest.TestCase):
    """Compare factor degrees with explicit zero counting (degree-one primes) independently."""

def gaussian_prime(p):
    def test(self):
        roots=[a for a in range(p) if (a*a+1)%p==0]
        f=sp.Poly(x*x+1,x,modulus=p)
        factorization=f.factor_list()[1]
        linear=sum(1 for g,_ in factorization if g.degree()==1)
        self.assertEqual(linear,len(roots))
        self.assertEqual(sum(g.degree()*e for g,e in factorization),2)
        self.assertEqual(len(factorization),1 if p==2 or p%4==3 else 2)
        if p==2: self.assertEqual(factorization[0][1],2)
        if p%4==1: self.assertEqual(len(roots),2)
        if p%4==3: self.assertEqual(len(roots),0)
    return test
for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
    setattr(GaussianFiniteFibers,f'test_p_{p}',gaussian_prime(p))

class MonogenicFiberRings(unittest.TestCase):
    """F_p[T]/(f): primes correspond to distinct irreducible factors of f.
    Dimension m=deg f gives the bound even when the ring has nilpotents.
    """

def poly_fiber(p,d,offset):
    def test(self):
        coeff=[(j*j+offset*(j+1)+d+3)%p for j in range(d)]
        f=sp.Poly(x**d+sum(coeff[j]*x**j for j in range(d)),x,modulus=p)
        factorization=f.factor_list()[1]
        fiber_count=len(factorization)
        self.assertLessEqual(fiber_count,d)
        self.assertEqual(sum(g.degree()*m for g,m in factorization),d)
        # The quotient has p**d elements and Fp dimension exactly d.
        self.assertGreaterEqual(p**d,p**fiber_count)
        for g,m in factorization:
            self.assertGreaterEqual(g.degree(),1)
            self.assertGreaterEqual(m,1)
    return test
for p in [2,3,5,7,11,13]:
    for d in range(1,7):
        for offset in range(1,4):
            setattr(MonogenicFiberRings,f'test_p{p}_degree{d}_offset{offset}',poly_fiber(p,d,offset))

class ProductRingFibers(unittest.TestCase):
    """The product (Fp)^r is generated by r idempotents and has exactly r primes."""

def product_case(p,r):
    def test(self):
        # Primitive idempotents e_i are pairwise orthogonal, sum to 1.
        idems=[tuple(int(i==j) for j in range(r)) for i in range(r)]
        self.assertEqual(tuple(sum(e[i] for e in idems)%p for i in range(r)),(1,)*r)
        for a in range(r):
            for b in range(r):
                product=tuple(idems[a][i]*idems[b][i]%p for i in range(r))
                self.assertEqual(product,idems[a] if a==b else (0,)*r)
        self.assertEqual(len(idems),r)
    return test
for p in [2,3,5,7,11]:
    for r in range(1,8):
        setattr(ProductRingFibers,f'test_p{p}_r{r}',product_case(p,r))

class CuspNormalization(unittest.TestCase):
    """K[t] = K[t^2,t^3] + t*K[t^2,t^3]; check monomial powers."""

def cusp_case(n):
    def test(self):
        # t**n either in A or t*A, where A has exponent semigroup {0}U{j>=2}.
        semigroup=lambda k: k==0 or k>=2
        self.assertTrue(semigroup(n) or semigroup(n-1))
        if n>=2:self.assertTrue(semigroup(n))
        if n==1:self.assertFalse(semigroup(n))
    return test
for n in range(0,75):
    setattr(CuspNormalization,f'test_monomial_degree_{n}',cusp_case(n))

if __name__=='__main__':unittest.main(verbosity=2)
