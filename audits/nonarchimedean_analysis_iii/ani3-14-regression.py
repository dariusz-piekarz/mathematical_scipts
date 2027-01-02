"""Finite models for orthogonal sums, approximate constants and best line approximation."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(cond):
    global count
    assert cond
    count+=1

def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)

vals=sorted({Q(i,j) for i in range(-4,5) for j in (1,3)})
def nrm(x,w):return max(wi*a3(xi) for wi,xi in zip(w,x))
# Almost-dependent normalized pair and optimal t.
for eps in (Q(3),Q(9),Q(27),Q(3,2)):
    t=a3(eps);check(0<t<1)
    for a,b in product(vals, repeat=2):
        N=max(a3(a+b),a3(b*eps))
        check(t*max(a3(a),a3(b))<=N<=max(a3(a),a3(b)))
    check(max(a3(1-1),a3(-eps))==t)
# Exact closest point to a weighted line.
xs=list(product((Q(0),Q(1),Q(-1),Q(3),Q(1,3)),repeat=2))
for w,x,u in product(((Q(1),Q(1)),(Q(1,2),Q(3)),(Q(7),Q(1,3))),xs,xs):
    Nu=nrm(u,w)
    if Nu==0:continue
    j=max(range(2),key=lambda j:w[j]*a3(u[j]))
    a=x[j]/u[j]
    xa=tuple(v-a*z for v,z in zip(x,u))
    for b in vals:
        xb=tuple(v-b*z for v,z in zip(x,u))
        check(a3(a-b)*Nu<=nrm(xb,w))
        check(nrm(xa,w)<=nrm(xb,w))
# Approximate step in max norm M horizontal, residual z with nonzero y.
for u,z,a in product(vals,xs,vals):
    if z[1]==0:continue
    Nz=nrm(z,(1,1))
    dist=a3(z[1])
    s=dist/Nz
    check(0<s<=1)
    N=nrm((u+a*z[0],a*z[1]),(1,1))
    check(N>=s*max(a3(u),a3(a)*Nz))
# Rescaling arbitrary rational positive weights into (rho,1].
for w in (Q(i,7) for i in range(1,100)):
    n=min(j for j in range(-30,31) if Q(1,3)**j*w<=1)
    check(Q(1,3)<Q(1,3)**n*w<=1)
# Perturb the almost-dependent pair below its optimal constant.
for eps in (Q(3),Q(9),Q(27)):
    t=a3(eps)
    for h,k in product(xs,repeat=2):
        v1=(1+3*eps*h[0],3*eps*h[1])
        v2=(1+3*eps*k[0],eps+3*eps*k[1])
        if max(nrm((v1[0]-1,v1[1]),(1,1)),nrm((v2[0]-1,v2[1]-eps),(1,1)))>=t:continue
        for a,b in product(vals[:5],repeat=2):
            check(nrm((a*v1[0]+b*v2[0],a*v1[1]+b*v2[1]),(1,1))==nrm((a+b,b*eps),(1,1)))
print(f"ANI3-14: {count} exact assertions PASS")
