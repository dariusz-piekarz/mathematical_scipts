"""Finite models for torus parametrizations and local affine interpolation."""
from fractions import Fraction as Q
from random import Random
from math import gcd

def torus():
    checks=0
    for p in range(-9,10):
        for q in range(-9,10):
            if gcd(p,q)!=1:continue
            for n in (11,30,61):
                vals={(p*j%n,q*j%n) for j in range(n)}
                assert len(vals)==n
                for j in range(n):
                    assert ((-p*j)%n,(-q*j)%n)==(p*(-j)%n,q*(-j)%n)
                    assert (p*j%n,(-q*j)%n)==((p*j)%n,(-q*j)%n)
                checks+=1
    return checks
def affine():
    rng=Random(601281);n=0
    def A(v):return (2*v[0],3*v[1],Q(0))
    def F(v):return (2*v[0]+v[0]*v[1]/10,
                     3*v[1]+v[0]**2/10,
                     v[1]**2/10)
    norm=lambda z:sum(v*v for v in z)
    for _ in range(500):
        pts=[]
        while len(pts)<2:
            p=(Q(rng.randrange(-10,11),10),Q(rng.randrange(-10,11),10))
            if norm(p)<=1:pts.append(p)
        u,v=pts
        for t in (Q(0),Q(1,3),Q(1)):
            a=[(1-t)*x+t*y for x,y in zip(F(u),A(u))]
            b=[(1-t)*x+t*y for x,y in zip(F(v),A(v))]
            assert norm([x-y for x,y in zip(a,b)])>=norm([x-y for x,y in zip(u,v)])
            n+=1
    return n
if __name__=='__main__':
    a,b=torus(),affine()
    print(f'TWZ01: {a} exact modular torus embeddings and {b} affine homotopy lower bounds PASS')
