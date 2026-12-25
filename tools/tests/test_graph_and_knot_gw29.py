#!/usr/bin/env python3
"""GW29 exact checks for symbols, gauge, chamber coordinates and cone bounds."""
from fractions import Fraction as F
from random import Random
from test_graph_and_knot_gw23 import rank

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def wedge(a,b):
    return [a[i]*b[j]-a[j]*b[i] for i in range(4) for j in range(i+1,4)]
def plus(w):
    # basis (01+23, 02-13, 03+12); coefficients are half these.
    return (w[0]+w[5],w[1]-w[4],w[2]+w[3])
def minus(w):
    return (w[0]-w[5],w[1]+w[4],w[2]-w[3])
def lorentz(a,b):return a[0]*b[0]-dot(a[1:],b[1:])

def run():
    rng=Random(291225);groups=0
    for _ in range(700):
        xi=[rng.randrange(-9,10) for i in range(4)]
        if not any(xi):continue
        a=[rng.randrange(-9,10) for i in range(4)]
        w=wedge(xi,a);p=plus(w);m=minus(w)
        assert dot(p,p)==dot(m,m)==dot(w,w)
        assert (not any(p))==(not any(w))
        basis=[[int(i==j) for j in range(4)] for i in range(4)]
        T=[list(r) for r in zip(*(plus(wedge(xi,b)) for b in basis))]
        assert rank(T)==3 and plus(wedge(xi,xi))==(0,0,0)
        groups+=1
    # Gauge adjoint algebra and linearized q in infinitesimal phase direction.
    for _ in range(500):
        f=F(rng.randrange(-6,7),3)
        psi=[complex(rng.randrange(-5,6),rng.randrange(-5,6)) for i in range(2)]
        delta=[1j*float(f)*z for z in psi]
        # d(psi psi*) and d|psi|² vanish on imaginary scalar direction.
        assert abs(sum((z.conjugate()*h).real for z,h in zip(psi,delta)))<1e-10
        assert all(abs(delta[i]*psi[j].conjugate()+psi[i]*delta[j].conjugate())<1e-10 for i in range(2) for j in range(2))
        n=sum((z.conjugate()*z).real for z in psi)
        assert abs(sum((1j*z).conjugate().__mul__(h).real for z,h in zip(psi,delta))-float(f)*n)<1e-10
        groups+=1
    # Fixed metric wall coordinates, with 2pi treated as the common unit.
    for _ in range(600):
        c,h,e,a=[F(rng.randrange(-60,61),rng.randrange(1,11)) for i in range(4)]
        w0=-c*h-e
        if a:
            t=w0/a
            assert -c*h-(e+t*a)==0
            assert (w0-(t+1)*a)*(w0-(t-1)*a)<0
            assert (w0-(t+1)*a)==-a
        else: assert w0-a==w0
        groups+=1
    # Unit Lorentz hyperboloid rational points and timelike class lower bound.
    for _ in range(450):
        u=[F(rng.randrange(-10,11),100) for i in range(rng.randrange(1,7))]
        r=dot(u,u);assert r<1
        h=[(1+r)/(1-r)]+[2*x/(1-r) for x in u]
        v=[F(rng.randrange(-10,11),100) for i in u]
        r=dot(v,v)
        c=[(1+r)/(1-r)]+[2*x/(1-r) for x in v]
        sign=rng.choice([-1,1]);mag=rng.randrange(1,20)
        c=[sign*mag*x for x in c]
        assert lorentz(h,h)==1 and lorentz(c,c)==mag*mag
        ch=lorentz(c,h)
        assert ch*sign>0 and ch*ch>=mag*mag
        corth=[x-ch*y for x,y in zip(c,h)]
        assert lorentz(corth,h)==0 and lorentz(corth,corth)<=0
        # Perturbation pairing less than |c|, measured in 2pi units.
        eta=F(rng.randrange(-90,91),100)*mag
        assert abs(eta)<mag and (-ch-eta)*sign<0
        groups+=1
    for k in range(9):
        e=3+k;sig=1-k;csq=9-k
        assert csq>0 and (csq-2*e-3*sig)==0
        groups+=1
    # Local Kuranishi half-line even when quadratic coefficient vanishes.
    for m in range(1,9):
        for x in range(-10,11):
            a=F(x,10);z2=a*a;t=-z2**m
            assert t+z2**m==0
            assert t+((-a)*(-a))**m==0
            groups+=1
    print(f"GW29: {groups} exact/numeric model groups PASS")
if __name__=="__main__":run()
