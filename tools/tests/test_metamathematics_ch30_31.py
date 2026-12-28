"""Finite regressions for MMT-30/31; not general normalization proofs."""
from pathlib import Path
import unittest
import re
from tools.tests.logic_model_sources import logic_model_sources
DIR=Path(__file__).resolve().parents[2]/'chapters/pl/metamathematics'


def typ(t,ctx):
    op,*args=t
    if op=='v': return ctx.get(args[0])
    if op=='lam':
        u,a,m=args; b=typ(m,ctx|{u:a})
        return ('arr',a,b) if b is not None else None
    if op=='app':
        f,a=args; F=typ(f,ctx); A=typ(a,ctx)
        return F[2] if isinstance(F,tuple) and F[0]=='arr' and A==F[1] else None
    if op=='pair':
        A,B=(typ(x,ctx) for x in args)
        return ('prod',A,B) if A is not None and B is not None else None
    if op=='pr':
        i,m=args; P=typ(m,ctx)
        return P[i] if isinstance(P,tuple) and P[0]=='prod' and i in (1,2) else None
    if op=='in':
        i,S,m=args
        return S if isinstance(S,tuple) and S[0]=='sum' and i in (1,2) and typ(m,ctx)==S[i] else None
    if op=='case':
        m,u,N,v,K=args; S=typ(m,ctx)
        if not isinstance(S,tuple) or S[0]!='sum': return None
        C=typ(N,ctx|{u:S[1]}); E=typ(K,ctx|{v:S[2]})
        return C if C==E else None
    if op=='abort':
        C,m=args; return C if typ(m,ctx)=='0' else None
    raise ValueError(op)


def v(x): return ('v',x)
def lam(u,A,M): return ('lam',u,A,M)
def app(M,N): return ('app',M,N)


class MMT30(unittest.TestCase):
    def test_beta_and_projection_duplicate_example(self):
        a='A'; N=v('n'); ctx={'n':a}
        p=('pr',2,app(lam('u',a,('pair',v('u'),v('u'))),N))
        q=('pr',2,('pair',N,N))
        self.assertEqual(typ(p,ctx),a)
        self.assertEqual(typ(q,ctx),a)
        self.assertEqual(typ(N,ctx),a)

    def test_permutation_case_projection(self):
        a,b,c,d='A','B','C','D';ctx={'p':('sum',a,b),'n':('prod',c,d),'k':('prod',c,d)}
        before=('pr',1,('case',v('p'),'u',v('n'),'w',v('k')))
        after=('case',v('p'),'u',('pr',1,v('n')),'w',('pr',1,v('k')))
        self.assertEqual(typ(before,ctx),c);self.assertEqual(typ(after,ctx),c)

    def test_hereditary_order(self):
        for r in range(1,8):
            for i in (0,1):
                for size in range(1,8):
                    self.assertLess((r-1,1,100),(r,i,size))
                    self.assertLess((r,i,size-1),(r,i,size))
                    if i==1: self.assertLess((r,0,100),(r,i,size))

    def test_inventory_and_references(self):
        self.check_source('30',8)
    def check_source(self,n,count):
        s=next(DIR.glob(n+'-*')).read_text()
        labels=[l for p in logic_model_sources(DIR) for l in re.findall(r'\\label\{([^}]+)\}',p.read_text())]
        self.assertFalse(set(re.findall(r'\\(?:ref|eqref|autoref)\{([^}]+)\}',s))-set(labels))
        self.assertEqual(s.count(r'\begin{proof}'),count)
        self.assertEqual(s.count(r'\end{proof}'),count)


class MMT31(unittest.TestCase):
    def test_combinators_and_selfapplication(self):
        A,B,C='A','B','C'
        self.assertEqual(typ(lam('u',A,v('u')),{}),('arr',A,A))
        t=lam('f',('arr',B,C),lam('g',('arr',A,B),lam('u',A,app(v('f'),app(v('g'),v('u'))))))
        self.assertEqual(typ(t,{}),('arr',('arr',B,C),('arr',('arr',A,B),('arr',A,C))))
        for T in (A,('arr',A,A),('arr',('arr',A,B),C),('prod',A,B)):
            self.assertIsNone(typ(lam('u',T,app(v('u'),v('u'))),{}))

    def test_double_negated_excluded_middle_term(self):
        q='q'; S=('sum',q,('arr',q,'0'))
        n=lam('k',('arr',S,'0'),app(v('k'),('in',2,S,lam('x',q,app(v('k'),('in',1,S,v('x')))))))
        self.assertEqual(typ(n,{}),('arr',('arr',S,'0'),'0'))

    def test_numeral_typing(self):
        A='A';NA=('arr',('arr',A,A),('arr',A,A))
        for n in range(12):
            M=v('x')
            for _ in range(n): M=app(v('f'),M)
            self.assertEqual(typ(lam('f',('arr',A,A),lam('x',A,M)),{}),NA)

    def test_inventory_and_references(self):
        MMT30.check_source(self,'31',10)
