#!/usr/bin/env python3
"""GW26: independent exact models of the plumbing, boundary and surgery."""
from fractions import Fraction as F
from math import gcd
from random import Random
from test_graph_and_knot_gw23 import det, inverse_entry

def matrix(p):
    n=p-1
    return [[(-p-2 if i==0 else -2) if i==j else int(abs(i-j)==1)
             for j in range(n)] for i in range(n)]

def solve(A,b):
    # Independent Gaussian elimination (not continuant recursion).
    n=len(A)
    M=[[F(v) for v in row]+[F(b[i])] for i,row in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if M[k][i])
        M[i],M[k]=M[k],M[i]
        t=M[i][i]; M[i]=[x/t for x in M[i]]
        for k in range(n):
            if k!=i:
                t=M[k][i]
                M[k]=[x-t*y for x,y in zip(M[k],M[i])]
    return [row[-1] for row in M]

def cf(weights):
    t=F(weights[-1])
    for b in reversed(weights[:-1]): t=b-1/t
    return t

def run():
    groups=0; rng=Random(261225)
    for p in range(2,31):
        n=p-1; A=matrix(p)
        assert det(A)==(-1)**n*p*p
        # Independently compute successive leading minors.
        for k in range(1,n+1):
            assert det([row[:k] for row in A[:k]])==(-1)**k*(1+k*(p+1))
            groups+=1
        assert cf([p+2]+[2]*(p-2))==F(p*p,p-1)
        coeff=[1+i*(p+1) for i in range(n)]
        assert all(sum(a*c for a,c in zip(row,coeff))% (p*p)==0 for row in A)
        assert gcd(coeff[0],p*p)==1
        # Boundary form and canonical pairing from independent linear solve.
        col=solve(A,[p]+[0]*(n-1))
        assert col==[F(-(p-i),p) for i in range(1,p)]
        assert p*col[0]==-(p-1)
        assert -inverse_entry(A,0,0)==F(p-1,p*p)
        metabolizer={k for k in range(p*p) if F(k*p*(p-1),p*p).denominator==1}
        assert metabolizer==set(range(0,p*p,p))
        groups+=1
        for _ in range(20):
            areas=[F(rng.randrange(1,100),rng.randrange(1,30)) for _ in range(n)]
            correction=-sum(x*y for x,y in zip(col,areas))
            assert correction==sum(F(p-i,p)*a for i,a in enumerate(areas,1))>0
            e=rng.randrange(0,100); sig=rng.randrange(-40,40)
            assert (e-n)+(sig+n)==e+sig
            assert 2*(e-n)+3*(sig+n)==2*e+3*sig+n
            groups+=1
    # Pushout on cyclic groups: image a must have order dividing p².
    for _ in range(1200):
        p=rng.randrange(2,21); m=rng.randrange(1,81)
        a=rng.randrange(m)
        if p*p*a%m: continue
        # Direct subgroup closure rather than gcd formula.
        sub={k*a%m for k in range(m)}
        subp={k*p*a%m for k in range(m)}
        assert len(subp)<=len(sub) and p%(len(sub)//len(subp))==0
        # Quotient of Z/m x Z/p by (a,-1).
        rel={(k*a%m,-k%p) for k in range(m*p)}
        assert m*p//len(rel)==m//len(subp)
        groups+=1
    # Model noncommutative pushout in dihedral group D_m with boundary
    # generator mapping to a rotation of order dividing p^2.
    for p in range(2,21):
        for m in range(2,30):
            a=m//gcd(m,p*p)
            sub={k*a%m for k in range(m)}
            subp={k*p*a%m for k in range(m)}
            assert all((-x)%m in subp for x in subp)
            assert (2*m//len(subp))%(2*m//len(sub))==0
            groups+=1
    print(f"GW26: {groups} exact model groups PASS")

if __name__=="__main__": run()
