#!/usr/bin/env python3
"""Independent geometric/numerical and exact local sign checks for contact knots."""
from math import sin,cos,pi,atan2,sqrt,gcd
from itertools import product
from fractions import Fraction as F
import random

def K(t,a=1,b=1):
    return a*cos(t),-3*b/a*sin(t)*cos(t),b*sin(t)**3
def deriv(t,a=1,b=1):
    return -a*sin(t),-3*b/a*cos(2*t),3*b*sin(t)**2*cos(t)
def xy2(t,a=1,b=1):
    return -a*cos(t),6*b/a*sin(2*t)
def winding(points):
    angles=[atan2(y,x) for x,y in points]
    s=sum((angles[(i+1)%len(angles)]-angles[i]+pi)%(2*pi)-pi for i in range(len(angles)))
    return round(s/(2*pi))
def run():
    ncheck=0
    # Legendrian parametric model and contact push off (exact expansion evaluated).
    for i in range(1440):
        t=2*pi*i/1440
        x,y,z=K(t);dx,dy,dz=deriv(t);ddx,ddy=xy2(t)
        assert abs(dz-y*dx)<1e-12
        assert dx*dx+dy*dy>0.48
        for e in (-.001,.001):
            xe=x+e*dy;ye=y-e*dx;ze=z+e*y*dy
            dxe=dx+e*ddy;dye=dy-e*ddx;dze=dz+e*(dy*dy+y*ddy)
            alpha=dze-ye*dxe
            assert abs(alpha-(e*(dx*dx+dy*dy)+e*e*dx*ddy))<1e-11
            assert alpha*e>0
        ncheck+=1
    # Each cusp mixed crossing has negative sign in the oriented front chart.
    for a,b,n in product(range(-4,5),range(-4,5),range(1,12)):
        if not a or not b: continue
        t=F(n,20)*(1 if b>0 else -1)
        eps=2*b*t**3
        assert eps>0
        slope1=3*b*t/(2*a);slope2=-slope1
        v1=(2*a*t,3*b*t*t);v2=(-2*a*t,3*b*t*t)
        over,under=(v1,v2) if slope1<slope2 else (v2,v1)
        assert over[0]*under[1]-over[1]*under[0]<0
        ncheck+=1
    # Standard unknot variants; Lagrangian crossing signs, rotation and height.
    for a,b in product([.5,1,2,3],repeat=2):
        pts=[deriv(2*pi*i/720,a,b)[:2] for i in range(720)]
        assert winding(pts)==0
        top=K(pi/2,a,b);bottom=K(3*pi/2,a,b)
        assert max(abs(top[i]-bottom[i]) for i in (0,1))<1e-12
        assert abs(top[2]-bottom[2]-2*b)<1e-12
        v=deriv(pi/2,a,b)[:2];w=deriv(3*pi/2,a,b)[:2]
        assert v[0]*w[1]-v[1]*w[0]<0
        ncheck+=1
    # Hopf Reeb field on S^3, complex orthogonal nonzero V.
    rng=random.Random(631225)
    for _ in range(400):
        Z=[rng.uniform(-1,1) for i in range(4)]
        norm=sqrt(sum(v*v for v in Z));x,y,u,v=[p/norm for p in Z]
        R=(-2*y,2*x,-2*v,2*u)
        assert abs(x*R[0]+y*R[1]+u*R[2]+v*R[3])<1e-12
        assert abs((x*R[1]-y*R[0]+u*R[3]-v*R[2])/2-1)<1e-12
        z=complex(x,y);w=complex(u,v);V=(-w.conjugate(),z.conjugate())
        assert abs(z.conjugate()*V[0]+w.conjugate()*V[1])<1e-12
        assert abs(abs(V[0])**2+abs(V[1])**2-1)<1e-12
        ncheck+=1
    for p,q in product(range(20),repeat=2):
        tb=-1-p-q;rot=p-q
        assert tb+abs(rot)==-1-2*min(p,q)
        assert tb-rot==-1-2*p and tb+rot==-1-2*q
        ncheck+=1
    for p,q in product(range(2,20),repeat=2):
        if gcd(p,q)!=1:continue
        genus=(p-1)*(q-1)//2
        tb=p*q-p-q
        assert tb==2*genus-1==q*(p-1)-p
        ncheck+=1
    print(f"GW63: {ncheck} exact/numeric model groups PASS")
if __name__=="__main__":run()
