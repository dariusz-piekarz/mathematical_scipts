"""Finite exact regressions for analytic order and the scaled Mahler basis."""
from fractions import Fraction as Q
from math import factorial, isqrt
from random import Random

def vp(x,p):
    x=Q(x)
    if not x: return float('inf')
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0: a//=p; e+=1
    while b%p==0: b//=p; e-=1
    return e

def factv(n,p):
    t=n; total=0
    while t:
        t//=p; total+=t
    return total

def mul_lin(poly,a,b):
    out=[Q(0)]*(len(poly)+1)
    for i,c in enumerate(poly): out[i]+=a*c; out[i+1]+=b*c
    return out

def restricted(p,h,n,a):
    M=p**h
    poly=[Q(factorial(n//M),factorial(n))]
    for j in range(n): poly=mul_lin(poly,a-j,M)
    return poly

def red(x,p):
    x=Q(x)
    assert vp(x,p)>=0
    return x.numerator*pow(x.denominator,-1,p)%p

def deg(poly):
    return max((i for i,c in enumerate(poly) if c),default=-1)

def polyadd_scaled(u,v,c,p):
    for i,x in enumerate(v): u[i]=(u[i]+c*x)%p

rng=Random(4712); count=0
for p,hs in [(2,range(4)),(3,range(3)),(5,range(2)),(7,range(2))]:
    for q in range(120):
        assert factv(q,p)==vp(factorial(q),p)
        count+=1
    for h in hs:
        M=p**h; D=3; N=(D+1)*M
        pol={}; mod={}
        for n in range(N):
            q,r=divmod(n,M)
            norms=[]
            for a in range(M):
                P=restricted(p,h,n,a)
                pol[n,a]=P
                V=min(vp(c,p) for c in P)
                norms.append(V)
                assert V>=0
                R=[red(c,p) for c in P]
                mod[n,a]=R
                if a<r: assert deg(R)==-1
                elif a==r: assert deg(R)==q
                else: assert deg(R) in (-1,q)
                count+=2
                s=sum(min(vp(a-j,p),h) for j in range(n))
                assert s==sum(sum((a-j)%p**t==0 for j in range(n)) for t in range(1,h+1))
                assert factv(n,p)-factv(q,p)==sum(n//p**t for t in range(1,h+1))
                count+=2
            assert min(norms)==0
            count+=1
        # Construct arbitrary reduced tuples of degree <=D by descending
        # degree and forward substitution in the triangular leading matrix.
        for _ in range(4):
            target=[[rng.randrange(p) for _ in range(N)] for a in range(M)]
            for a in range(M): target[a][D+1:]=[0]*(N-D-1)
            rem=[row[:] for row in target]
            coords=[0]*N
            for q in range(D,-1,-1):
                for r in range(M):
                    n=q*M+r
                    lead=mod[n,r][q]
                    assert lead
                    coeff=rem[r][q]*pow(lead,-1,p)%p
                    coords[n]=coeff
                    for a in range(M):
                        polyadd_scaled(rem[a],mod[n,a],-coeff,p)
                assert all(row[q]==0 for row in rem)
                count+=M+1
            assert not any(any(row) for row in rem)
            count+=1
            # Reconstruct and verify the isometric equality for lifts.
            for a in range(M):
                got=[0]*N
                for n in range(N): polyadd_scaled(got,mod[n,a],coords[n],p)
                assert got==target[a]
                count+=1
        for _ in range(4):
            coeffs=[Q(rng.randrange(-4,5),p**rng.randrange(4)) for i in range(N)]
            accum=[]
            for a in range(M):
                P=[Q(0)]*N
                for n,c in enumerate(coeffs):
                    for j,v in enumerate(pol[n,a]): P[j]+=c*v
                accum+=P
            assert min(vp(c,p) for c in accum)==min(vp(c,p) for c in coeffs)
            count+=1
            if N>1:
                cut=N//2
                tail=[]
                for a in range(M):
                    P=[Q(0)]*N
                    for n in range(cut+1,N):
                        for j,v in enumerate(pol[n,a]): P[j]+=coeffs[n]*v
                    tail+=P
                if cut+1<N:
                    assert min(vp(c,p) for c in tail)==min(vp(c,p) for c in coeffs[cut+1:])
                    count+=1
# Exact borderline for p=2, indicators and powers.
for k in range(1,11):
    n=2**k
    assert factv(n,2)==n-1
    assert vp(Q((-2)**n,2)/factorial(n),2)==0
    assert vp(Q(2**n,factorial(n)),2)==1
    assert vp(Q(2**n,factorial(n//2)),2)==n//2+1
    count+=4
for p in (2,3,5,7):
    for n in range(1,100):
        assert factv(n,p)<=Q(n,p-1)
        assert vp(p**isqrt(n),p)==isqrt(n)
        assert vp(p**p-p,p)==1
        count+=3
print(count,'exact regression cases PASS')
