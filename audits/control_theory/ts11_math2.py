"""Reproducible exact tests of generic Routh-Hurwitz and Jury criteria."""
import sympy as sp
import numpy as np
from collections import Counter
rng=np.random.default_rng(2026122411);count=Counter();z=sp.Symbol('z');w=sp.Symbol('w')
def check(name,condition):
    assert condition,name
    count[name]+=1
def coeff(p):
    return sp.Poly(p,z).all_coeffs()
def routh(a):
    n=len(a)-1
    if n==0:return [a[0]]
    r0=a[0::2]+[0]*(n+2-len(a[0::2]))
    r1=a[1::2]+[0]*(n+2-len(a[1::2]))
    rows=[list(map(sp.Rational,r0)),list(map(sp.Rational,r1))]
    for i in range(n-1):
        if rows[-1][0]==0:return None
        r,s=rows[-2],rows[-1]
        rows.append([r[j+1]-r[0]*s[j+1]/s[0] for j in range(len(r)-1)]+[sp.Rational(0)])
    if any(r[0]==0 for r in rows):return None
    return [r[0] for r in rows]
def changes(r):return sum(1 for x,y in zip(r,r[1:]) if x*y<0)
def Hdelta(a,k):
    n=len(a)-1
    return sp.Matrix(k,k,lambda i,j:a[2*(j+1)-(i+1)] if 0<=2*(j+1)-(i+1)<=n else 0).det()
def rreduce(a):
    n=len(a)-1
    return [a[i+1] if i%2==0 else a[i+1]-a[0]*(a[i+2] if i+2<=n else 0)/a[1] for i in range(n)]
def jury(a):
    while len(a)>1:
        if abs(a[-1])>=abs(a[0]):return False
        a=[a[0]*a[j]-a[-1]*a[-1-j] for j in range(len(a)-1)]
    return True
# Exact constructed roots, some pure imaginary, some repeated, both real and conjugate.
def constructed(n):
    roots=[]
    while len(roots)<n:
        a=sp.Rational(int(rng.integers(-4,5)),2)
        if len(roots)+2<=n and rng.random()<.5:
            b=sp.Rational(int(rng.integers(1,5)),2)
            roots.extend([a+sp.I*b,a-sp.I*b])
        else:roots.append(a)
    return roots
for j in range(165):
    n=1+j%7
    roots=constructed(n)
    p=sp.prod(z-r for r in roots).expand(complex=False)
    pp=sp.Poly(p,z);a=pp.all_coeffs()
    ns=sum(1 for r in roots if sp.re(r)>0);ni=sum(1 for r in roots if sp.re(r)==0)
    stable=all(sp.re(r)<0 for r in roots)
    ds=(a[0]>0 and all(Hdelta(a,k)>0 for k in range(1,n+1)))
    check('Hurwitz minors exact root truth',ds==stable)
    check('Jury exact root truth',jury(list(a))==all(sp.Abs(r)<1 for r in roots))
    rr=routh(a)
    if rr is not None:
        check('nondegenerate Routh no axis roots',ni==0)
        check('Routh sign exact root count',changes(rr)==ns)
    if a[1]!=0:
        q=rreduce(a)
        for k in range(1,n+1):
            delta=1 if k==1 else Hdelta(q,k-1)
            check('Hurwitz reduction exact minors',Hdelta(a,k)==a[1]*delta)
    # All real parts are multiples of 1/2, so any |epsilon| below 1/2 preserves
    # nonzero signs. Find a nondegenerate arithmetic shift in both directions.
    for sign in (-1,1):
        for d in range(11,60):
            e=sp.Rational(sign,d)
            qcoeff=sp.Poly(p.subs(z,z+e).expand(),z).all_coeffs()
            rr=routh(qcoeff)
            if rr is not None:break
        else:raise AssertionError('no nondegenerate shift found')
        check('degenerate exact shift counts',changes(rr)==ns+(ni if sign<0 else 0))
    if pp.eval(-1)!=0:
        Q=sp.Poly(sum(a[j]*(1+w)**(n-j)*(1-w)**j for j in range(n+1)),w)
        ca=Q.all_coeffs();ca=[v*sp.sign(ca[0]) for v in ca]
        check('Cayley preserves polynomial degree',Q.degree()==n)
        check('Cayley agrees with Jury via Hurwitz',all(Hdelta(ca,k)>0 for k in range(1,n+1))==jury(list(a)))
# Stable families (avoid imbalance in random construction)
for j in range(80):
    n=1+j%6
    roots=[]
    while len(roots)<n:
        a=-sp.Rational(int(rng.integers(1,9)),3)
        if len(roots)+2<=n and rng.random()<.6:
            b=sp.Rational(int(rng.integers(1,10)),4);roots.extend([a+sp.I*b,a-sp.I*b])
        else:roots.append(a)
    p=sp.prod(z-r for r in roots).expand();a=coeff(p)
    rr=routh(a)
    check('stable Routh positive',rr is not None and all(x>0 for x in rr))
    for k in range(1,n+1):
        check('stable Hurwitz all minors',Hdelta(a,k)>0)
        check('Hurwitz product first column',Hdelta(a,k)==sp.prod(rr[1:k+1]))
for j in range(60):
    n=1+j%6
    roots=[]
    while len(roots)<n:
        a=sp.Rational(int(rng.integers(-3,4)),5)
        if len(roots)+2<=n and rng.random()<.6:
            b=sp.Rational(int(rng.integers(1,4)),5);roots.extend([a+sp.I*b,a-sp.I*b])
        else:roots.append(a)
    a=coeff(sp.prod(z-r for r in roots).expand())
    check('stable Jury constructed roots',jury(a))
# Exact examples: compare strict intervals to the algorithms.
for g in map(sp.Rational,range(-10,16)):
    a=[sp.Integer(1),sp.Integer(2),sp.Integer(3),g]
    check('cubic gain range',all(Hdelta(a,k)>0 for k in range(1,4))==(0<g<6))
for t in range(-20,21):
    k=sp.Rational(t,8);a=[sp.Integer(1),-k,sp.Rational(1,4)]
    check('Jury gain range',jury(a)==(-sp.Rational(5,4)<k<sp.Rational(5,4)))
for e in [sp.Rational(1,20),-sp.Rational(1,20)]:
    a=coeff(((z+e+1)*((z+e)**2+1)).expand())
    rr=routh(a)
    check('zero row example shift sign',changes(rr)==(0 if e>0 else 2))
# Exact higher-order Jury example and endpoint signs.
a=[sp.Integer(24),sp.Integer(-14),sp.Integer(-1),sp.Integer(1)]
b=[a[0]*a[j]-a[-1]*a[-1-j] for j in range(len(a)-1)]
check('cubic Jury first row',b==[575,-335,-10])
b=[v/5 for v in b]
c=[b[0]*b[j]-b[-1]*b[-1-j] for j in range(len(b)-1)]
check('cubic Jury second row',c==[13221,-7839])
check('cubic Jury stable',jury(a))
check('cubic Jury exact factorization',sp.expand((2*z-1)*(3*z-1)*(4*z+1))==24*z**3-14*z*z-z+1)
for j in range(60):
    n=1+j%6;roots=[]
    while len(roots)<n:
        a=sp.Rational(int(rng.integers(-3,4)),5)
        if len(roots)+2<=n and rng.random()<.5:
            b=sp.Rational(int(rng.integers(1,4)),5);roots.extend([a+sp.I*b,a-sp.I*b])
        else:roots.append(a)
    p=sp.Poly(sp.prod(z-r for r in roots).expand(),z)
    check('Jury endpoint signs',p.eval(1)>0 and (-1)**n*p.eval(-1)>0)
for name,n in sorted(count.items()):print(f'{name}: {n}')
print('PASS',sum(count.values()),'individual assertions')
