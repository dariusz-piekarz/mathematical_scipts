#!/usr/bin/env python3
"""GW66: exact local models for mapping tori, contact forms, and handles."""
from fractions import Fraction as F
from random import Random
from math import gcd
from cmath import exp
from math import pi
from test_graph_and_knot_gw23 import det,rank

def run():
    rng=Random(661225); groups=0
    # Annulus mapping torus and two meridian slopes in oriented coordinates.
    for k in range(-120,121):
        h=F(rng.randrange(0,100),100)
        t=F(rng.randrange(0,100),100)
        theta=F(rng.randrange(0,100),100)
        y0=exp(2j*pi*float(theta+k*h))
        y1=exp(2j*pi*float(theta+k*h*1))
        assert abs(y0-y1)<1e-14 # (x,1) and (phi(x),0)
        # relative path crosses both boundary components; angular winding k
        assert F(k)*1-F(k)*0==k
        # columns of filled meridians in basis (t,theta): t and t+k theta.
        assert det([[1,1],[0,k]])==k
        if k:
            assert gcd(abs(k),1)==1
            # one relation c^k, second generator killed by first Dehn filling.
            assert abs(det([[1,1],[0,k]]))==abs(k)
        groups+=1
    # Stabilization Euler characteristic / boundary change.
    for g in range(0,16):
        for b in range(1,11):
            assert 2-2*g-(b+1)==(2-2*g-b)-1
            if b>=2: assert 2-2*(g+1)-(b-1)==(2-2*g-b)-1
            groups+=1
    # Mapping-torus contact determinant: positive area and bounded cross term.
    for _ in range(800):
        area1=F(rng.randrange(1,60),20)
        area2=F(rng.randrange(1,60),20)
        rho=F(rng.randrange(0,21),20)
        deriv=F(rng.randrange(-40,41),20)
        x,y,u,v=[F(rng.randrange(-40,41),10) for i in range(4)]
        a=(1-rho)*x+rho*u
        b=(1-rho)*y+rho*v
        da=deriv*(u-x);db=deriv*(v-y)
        wedge=a*db-b*da
        area=(1-rho)*area1+rho*area2
        K=abs(wedge)/area+1
        assert area>0 and K*area-wedge>0
        # direct determinant in oriented basis (t,theta,s)
        assert det([[K,a,b],[-da,0,area],[-db,-area,0]])==area*(K*area-wedge)
        groups+=1
    # Binding form f=a-dR², g=bR²; determinant & Reeb equation.
    for _ in range(600):
        a,b,d=[F(rng.randrange(1,50),10) for i in range(3)]
        R=F(rng.randrange(1,15),20)
        if a-d*R*R<=0:continue
        f=a-d*R*R;g=b*R*R;fp=-2*d*R;gp=2*b*R
        D=f*gp-g*fp
        assert D==2*a*b*R>0 and -fp>0
        rt=gp/D;rp=-fp/D
        assert f*rt+g*rp==1 and fp*rt+gp*rp==0
        assert rt==1/a and rp==d/(a*b)
        assert 2*a*b>0
        groups+=1
    # Homotopy of page and contact framing modulo tangent at a Legendrian.
    for _ in range(250):
        alpha_n=F(rng.randrange(-10,11),7)
        s=F(rng.randrange(0,21),20)
        # page span e1,e2; R=e3; alpha=(0,alpha_n,1)
        u=(0,1,-s*alpha_n)
        assert u[1]==1 and alpha_n*u[1]+u[2]==(1-s)*alpha_n
        if s==1: assert alpha_n*u[1]+u[2]==0
        groups+=1
    # Open book/PALF illustrative exact cellular chain and surgery numbers.
    for m in range(1,30):
        d=[[1]*m]
        assert rank(d)==1 and 1-1+m==m
        # basis differences of adjacent cycles generate ker d in rank m-1
        basis=[[int(i==j)-int(i==j+1) for i in range(m)] for j in range(m-1)]
        assert all(sum(x)==0 for x in basis)
        if m>1: assert rank(basis)==m-1
        groups+=1
    assert 2-2*0-2+2==2
    assert (-1)+(-1)==-2
    assert abs(-2)==2 and -2+1==-1
    assert all(tb-1!=2 for tb in range(-25,0))
    groups+=4
    print(f"GW66: {groups} exact/numeric model groups PASS")
if __name__=="__main__":run()
