"""Numerical checks of ideal shapes, volume, strict concavity and peripheral data."""
import cmath
import math
from random import Random
import numpy as np
from scipy.integrate import quad

rng=Random(1401)
for _ in range(500):
    a,b,c=np.array([rng.uniform(.05,1) for _ in range(3)])
    a,b,c=np.pi*np.array([a,b,c])/(a+b+c)
    x,y,z=(1/math.tan(v) for v in (a,b,c))
    H=np.array([[x+z,z],[z,y+z]])
    assert abs(np.linalg.det(H)-1)<1e-10
    assert min(np.linalg.eigvalsh(H))>0
    shape=math.sin(b)/math.sin(c)*cmath.exp(1j*a)
    p=1/(1-shape);q=(shape-1)/shape
    assert p.imag>0 and q.imag>0
    assert abs(shape*p*q+1)<1e-12
    assert abs(sum(cmath.phase(v) for v in (shape,p,q))-math.pi)<1e-12

def L(a):return -quad(lambda x:math.log(2*math.sin(x)),0,a,epsabs=1e-10)[0]
for a in [.12,.4,.7,1.2,1.5]:
    wedge=-.25*quad(lambda f:math.log1p(-(math.cos(a)/math.cos(f))**2),-a,a,epsabs=1e-10)[0]
    assert abs(wedge-L(a))<1e-9
v3=3*L(math.pi/3)
assert abs(2*v3-2.0298832128193)<1e-10

zeta=cmath.exp(1j*math.pi/3)
tau=2-4/zeta
assert abs(tau-2j*math.sqrt(3))<1e-12
assert abs(zeta*(1-zeta)*zeta*(1-zeta)-1)<1e-12
for p in range(-9,10):
    for q in range(-9,10):
        if math.gcd(p,q)!=1:continue
        L1=abs(p+q*tau)/math.sqrt(tau.imag)
        tau2=1+tau
        assert abs(L1-abs(p-q+q*tau2)/math.sqrt(tau2.imag))<1e-12
print("TWZ14: 500 ideal shapes and concavity Hessians, 5 independent volume integrals, regular volume and normalized slope invariance PASS")

from itertools import combinations
# Independently reconstruct classes of ideal edges and vertices.
perms=((1,2,3,0),(3,0,1,2),(3,1,2,0),(0,2,1,3))
edges=list(combinations(range(4),2))
def quotient(items, pairs):
    root={x:x for x in items}
    def find(x):
        while root[x]!=x:x=root[x]
        return x
    for a,b in pairs:root[find(a)]=find(b)
    groups={}
    for x in items:groups.setdefault(find(x),set()).add(x)
    return list(groups.values())
v=quotient([(t,i) for t in (0,1) for i in range(4)],
    [((0,j),(1,p[j])) for i,p in enumerate(perms) for j in range(4) if j!=i])
e=quotient([(t,x) for t in (0,1) for x in edges],
    [((0,(j,k)),(1,tuple(sorted((p[j],p[k]))))) for i,p in enumerate(perms) for j,k in edges if i not in (j,k)])
assert len(v)==1 and sorted(map(len,e))==[6,6]
# Solve local shape equation with branch near zeta, compare derivative d v / d u.
def y_of_x(x):
    yy=cmath.sqrt(1-4/(x*(1-x)))
    return min(((1+yy)/2,(1-yy)/2),key=lambda y:abs(y-zeta))
for h in (1e-4,1e-5,1e-6):
    x=zeta+h
    y=y_of_x(x)
    u=cmath.log(y*(1-x)); vv=cmath.log((x*(1-x))**2)
    assert abs(x*(1-x)*y*(1-y)-1)<1e-11
    assert abs(vv/u-tau)<20*h
print("TWZ14: face pairing, local deformation and holonomy differential PASS")
