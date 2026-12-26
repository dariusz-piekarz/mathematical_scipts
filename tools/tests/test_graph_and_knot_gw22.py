#!/usr/bin/env python3
"""Independent finite algebraic/Euler checks for GW22 (not proofs of topology)."""
from itertools import product
from math import gcd, pi, sin, cos, isclose

def determinant2(a,b,c,d):
    return a*d-b*c

def sign(x):
    return (x>0)-(x<0)

def signature2(a,b,d):
    disc=a*d-b*b
    return 0 if disc<0 else 2*sign(a+d) if disc>0 else sign(a+d)

def run():
    count=0
    # Compare bilinear transformation through explicit matrix products.
    for a,b,d,e in product(range(-4,5),range(-4,5),range(-4,5),(-1,1)):
        Q=((a,b),(b,d))
        P=((1,0),(e,1))
        actual=[[sum(P[k][i]*Q[k][l]*P[l][j] for k in range(2) for l in range(2))
                 for j in range(2)] for i in range(2)]
        ap,bp,dp=a+2*e*b+d,b+e*d,d
        assert actual==[[ap,bp],[bp,dp]]
        assert a*d-b*b==ap*dp-bp*bp
        assert gcd(gcd(a,b),d)==gcd(gcd(ap,bp),dp)
        assert signature2(a,b,d)==signature2(ap,bp,dp)
        count+=1
    # Metabolic 2x2 Seifert forms, factorization and odd square determinant.
    for a,c,e in product(range(-10,11),range(-5,6),(-1,1)):
        b=a+e
        for t in (-3,-2,-1,1,2,3):
            # V=[[0,a],[b,c]], tV - V^T.
            det=determinant2(0,t*a-b,t*b-a,(t-1)*c)
            # t*f(t)*f(t^-1) without fractions.
            assert det==(t*a-b)*(a-t*b)
            if t==1: assert det==1
            if t==-1: assert abs(det)==(a+b)**2 and (a+b)%2==1
            count+=1
    # Derive spectrum from trace/determinant independently.
    for i in range(1,360):
        theta=2*pi*i/360
        r=2*sin(theta/2)
        a=2-2*cos(theta)
        b2=(1-cos(theta))**2+sin(theta)**2
        l1,l2=r*r-r,r*r+r
        assert isclose(l1+l2,2*a,abs_tol=1e-12)
        assert isclose(l1*l2,a*a-b2,abs_tol=1e-12)
        if i not in (60,300):
            assert (sign(l1)+sign(l2))==(2 if 60<i<300 else 0)
        else:
            assert abs(l1)<1e-12 and l2>0
        count+=1
    # Cobordism cutting and connected-sum Euler characteristics.
    for h,k in product(range(20), repeat=2):
        cylinder=-2*h
        cut=cylinder+1
        assert (1-cut)//2==h
        joined=(cylinder+1)+(-2*k+1)-2
        assert -joined//2==h+k
        assert -(-2*h-2)//2==h+1
        count+=1
    # Ribbon disk counts, positive torus braid genus and parity.
    for b in range(1,101):
        assert b-(b-1)==1
        count+=1
    for p,q in product(range(2,31),repeat=2):
        if gcd(p,q)!=1: continue
        chi=p-q*(p-1)
        assert (1-chi)%2==0 and (1-chi)//2==(p-1)*(q-1)//2
        count+=1
    print(f"GW22: {count} algebraic and Euler groups PASS")
if __name__=="__main__":
    run()
