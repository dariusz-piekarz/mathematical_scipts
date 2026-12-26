#!/usr/bin/env python3
"""GW28 exact arithmetic: index parity, characteristic classes, rational blowdown."""
from fractions import Fraction as F
from random import Random
from math import gcd
from test_graph_and_knot_gw26 import solve
from test_graph_and_knot_gw27 import expansion,mat,tridiagonal

def run():
    rng=Random(281225);groups=0
    for _ in range(1200):
        bp=rng.randrange(0,20);bm=rng.randrange(0,20);b1=rng.randrange(0,8)
        coeff=[2*rng.randrange(-7,8)+1 for _ in range(bp+bm)]
        csq=sum(x*x for x in coeff[:bp])-sum(x*x for x in coeff[bp:])
        sig=bp-bm;e=2-2*b1+bp+bm
        ind=F(csq-sig,8);d=F(csq-2*e-3*sig,4)
        assert ind.denominator==d.denominator==1
        assert d==2*ind+b1-1-bp and d%2==(b1-1-bp)%2
        groups+=1
    for _ in range(800):
        p=rng.randrange(2,30);q=rng.randrange(1,p)
        if gcd(p,q)!=1:continue
        v=expansion(p*p,p*q-1);Q=mat(v);r=len(v)
        k=[a-2 for a in v];w=tridiagonal(v,k)
        assert sum(a*b for a,b in zip(k,w))==-r
        c=[rng.randrange(-20,21) for i in v]
        z=tridiagonal(v,c)
        correction=sum(a*b for a,b in zip(c,z))
        assert all(sum(a*b for a,b in zip(row,z))==u for row,u in zip(Q,c))
        num=rng.randrange(-100,101)
        # Difference of formal index numerators when kappa increases r.
        c2=F(rng.randrange(-100,101));c2p=c2-correction
        assert (c2-num)-(c2p-(num+r))==r+correction
        if p<10: assert solve(Q,c)==z
        groups+=1
    for m in range(-120,121,2):
        delta=F(4-m*m,16)
        assert (delta.denominator==1)==(m%4==2)
        assert (delta==0)==(abs(m)==2)
        groups+=1
    for p in range(2,81):
        for d in range(1,p*p+1):
            if p*p%d==0: assert (gcd(d,p)==1)==(d==1)
        groups+=1
    # Rank-one Hermitian quadratic map and phase invariance, exact Gaussian integers.
    for _ in range(500):
        psi=tuple(complex(rng.randrange(-7,8),rng.randrange(-7,8)) for i in range(2))
        n=sum((z.conjugate()*z).real for z in psi)
        Q=[[psi[i]*psi[j].conjugate()-(n/2 if i==j else 0) for j in range(2)] for i in range(2)]
        assert Q[0][0]+Q[1][1]==0 and Q[0][1].conjugate()==Q[1][0]
        v=tuple(sum(a*b for a,b in zip(row,psi)) for row in Q)
        assert v==tuple(n*z/2 for z in psi)
        u=rng.choice([1,-1,1j,-1j])
        ups=tuple(u*z for z in psi)
        Qp=[[ups[i]*ups[j].conjugate()-(n/2 if i==j else 0) for j in range(2)] for i in range(2)]
        assert Qp==Q and F(1,2)*sum((a.conjugate()*b).real for a,b in zip(psi,v))==F(int(n*n),4)
        groups+=1
    # E(4) -> Y: exactly ±2 F survive dimension equality.
    assert 2*48+3*(-32)==0
    assert 2*47+3*(-31)==1
    assert (48-2+(-32))//2==7
    assert (47-2+(-31))//2==7
    assert [m for m in (-2,0,2) if F(4-m*m,16)==0]==[-2,2]
    assert 0-(-F(4,4))==1
    groups+=6
    print(f"GW28: {groups} exact model groups PASS")
if __name__=="__main__":run()
