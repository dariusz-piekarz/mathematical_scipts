"""Finite regressions of the trace predicate and code-specialization construction."""
import unittest
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def pair(a,b):
    s=a+b
    return s*(s+1)//2+b

def unpair(n):
    s=0
    while (s+1)*(s+2)//2<=n: s+=1
    b=n-s*(s+1)//2
    return s-b,b

def pack(xs):
    if len(xs)==1: return xs[0]
    return pair(xs[0],pack(xs[1:]))

def unpack(n,k):
    if k==1:return (n,)
    a,b=unpair(n)
    return (a,)+unpack(b,k-1)

# Structural representation of the exact prime-coded lists (exponents minus one).
# Direct nested integer prime powers grow too fast for finite regression tests.
def valid(d,j0,ins):
    return d>=1 and 0<=j0<len(ins) and all(
        (len(t)==1 and t[0]==2) or
        (len(t)==3 and t[0]==0 and 0<=t[1]<d and 0<=t[2]<len(ins)) or
        (len(t)==4 and t[0]==1 and 0<=t[1]<d and all(0<=j<len(ins) for j in t[2:]))
        for t in ins)

def step(ins,c):
    j,*r=c
    t=ins[j]
    if t[0]==2:return c
    if t[0]==0:
        r[t[1]]+=1
        return (t[2],*r)
    i,z,n=t[1:]
    if r[i]==0:return (z,*r)
    r[i]-=1
    return (n,*r)

def trace_ok(d,j0,ins,x,trace):
    return valid(d,j0,ins) and bool(trace) and trace[0]==(j0,x,*([0]*(d-1))) and all(
        len(c)==d+1 and 0<=c[0]<len(ins) and all(v>=0 for v in c[1:]) for c in trace
    ) and all(step(ins,a)==b for a,b in zip(trace,trace[1:])) and ins[trace[-1][0]][0]==2

class Kleene(unittest.TestCase):
    def test_multiargument_bijection(self):
        for k in range(1,5):
            for xs in product(range(4),repeat=k):
                self.assertEqual(unpack(pack(xs),k),xs)
            for n in range(100):
                self.assertEqual(pack(unpack(n,k)),n)
    def test_halt_trace_including_repeated_halt(self):
        ins=[(0,0,1),(2,)]
        trace=[(0,5),(1,6)]
        self.assertTrue(trace_ok(1,0,ins,5,trace))
        self.assertTrue(trace_ok(1,0,ins,5,trace+[(1,6)]))
        self.assertFalse(trace_ok(1,0,ins,5,[]))
        self.assertFalse(trace_ok(1,0,ins,5,[(0,5)]))
        self.assertFalse(trace_ok(1,0,ins,5,[(0,5),(1,7)]))
        self.assertTrue(trace_ok(1,0,[(2,)],7,[(0,7)]))
    def test_invalid_and_loop_trace(self):
        self.assertFalse(trace_ok(1,0,[(0,0,1)],0,[(0,0)]))
        self.assertFalse(trace_ok(1,0,[(1,0,0,0)],0,[(0,0)]*5))
        self.assertFalse(trace_ok(1,0,[(2,)],0,[(0,1)]))
    def test_constant_block_and_relocation(self):
        for a,b,i in product(range(6),range(5),range(2)):
            block=[(0,i,b+h+1) for h in range(a)]
            ins=[(2,)]*b+block+[(2,)]
            c=(b,0,0)
            for _ in range(a): c=step(ins,c)
            self.assertEqual(c[0],b+a)
            self.assertEqual(c[i+1],a)
            self.assertEqual(c[2-i],0)
    def test_partial_specialization_does_not_run_program(self):
        # If first argument vanishes, a sample function returns x; otherwise undefined.
        def g(a,x): return x if a==0 else None
        for a,x in product(range(5),repeat=2):
            specialized=lambda z, a=a: g(a,z)
            self.assertEqual(specialized(x),g(a,x))
    def test_actual_chapter(self):
        s=(ROOT/'chapters/pl/metamathematics/25-twierdzenia-kleene-ego-i-parametryzacja.tex').read_text()
        for label in ('thm:mmt-kleene-normal-form','thm:mmt-smn','thm:mmt-kleene-parametric','cor:mmt-kleene-uniform'):
            self.assertEqual(s.count(r'\label{'+label+'}'),1)
        self.assertIn(r'\langle0,i,b+h+1\rangle',s)

if __name__=="__main__":unittest.main()
