"""Finite witness checks for quantum lattice, density and Wigner proof."""
import itertools
import unittest
import random


def ident(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))


def add(a,b):
    return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))


def scale(a,c):
    return tuple(tuple(c*x for x in r) for r in a)


def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)


def kron(a,b):
    return tuple(tuple(aij*bij for aij in rowa for bij in rowb)
                 for rowa in a for rowb in b)


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


class QuantumAudit(unittest.TestCase):
    def test_peres_mermin_rank_one_projectors(self):
        x=((0,1),(1,0))
        y=((0,-1j),(1j,0))
        z=((1,0),(0,-1))
        i=ident(2)
        mat=((kron(x,i),kron(i,x),kron(x,x)),
             (kron(i,y),kron(y,i),kron(y,y)),
             (kron(x,y),kron(y,x),kron(z,z)))
        I=ident(4)
        groups=list(mat)+list(zip(*mat))
        for idx,(a,b,c) in enumerate(groups):
            self.assertEqual(mul(a,b),mul(b,a))
            projs=[scale(mul(add(I,scale(a,s)),add(I,scale(b,t))),.25)
                   for s,t in itertools.product((1,-1),repeat=2)]
            total=scale(I,0)
            for p in projs:
                total=add(total,p)
            self.assertEqual(total,I)
            for k,p in enumerate(projs):
                self.assertEqual(trace(p),1)
                self.assertEqual(mul(p,p),p)
                for q in projs[k+1:]:
                    self.assertEqual(mul(p,q),scale(I,0))
            self.assertEqual(mul(mul(a,b),c),scale(I,-1 if idx==5 else 1))

    def test_wigner_phase_coherence(self):
        for a,b in itertools.product((-1,1),repeat=2):
            self.assertEqual(1+(a+b)**2==5,a==b)
        rng=random.Random(42)
        for n in (2,3,7):
            x=[1]+[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for _ in range(n-1)]
            for sign in (-1,1):
                y=x if sign==1 else [z.conjugate() for z in x]
                for j in range(1,n):
                    self.assertAlmostEqual(abs(1-1j*x[j])**2,abs(1-sign*1j*y[j])**2)
                    self.assertAlmostEqual(abs(1+x[j])**2,abs(1+y[j])**2)

    def test_compatibility_boolean_in_projection_model(self):
        p=(1,1,0,0)
        q=(1,0,1,0)
        r=(0,1,1,0)
        parts=[]
        for signs in itertools.product((0,1),repeat=3):
            part=tuple(int(all(a[j]==s for a,s in zip((p,q,r),signs))) for j in range(4))
            parts.append(part)
        self.assertEqual(tuple(map(sum,zip(*parts))),(1,1,1,1))
        for a,b in itertools.combinations(parts,2):
            self.assertEqual(sum(x*y for x,y in zip(a,b)),0)
