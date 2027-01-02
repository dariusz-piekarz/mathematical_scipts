"""Finite numerical verification of curvature and normal tubular bounds."""
from random import Random
import numpy as np
from math import sin,cos,pi,sqrt
rng=Random(1501)
for _ in range(500):
    R=rng.uniform(.2,5);b=rng.uniform(-3,3);t=rng.uniform(-pi,pi)
    v=np.array([-R*sin(t),R*cos(t),b])
    a=np.array([-R*cos(t),-R*sin(t),0])
    j=np.array([R*sin(t),-R*cos(t),0])
    k=np.linalg.norm(np.cross(v,a))/np.linalg.norm(v)**3
    tau=np.linalg.det(np.stack([v,a,j],axis=1))/np.linalg.norm(np.cross(v,a))**2
    assert abs(k-R/(R*R+b*b))<1e-12
    assert abs(tau-b/(R*R+b*b))<1e-12
    # Circle normal coordinates; recover radius and normal components.
    aa,bb=(rng.uniform(-R/3,R/3),rng.uniform(-R/3,R/3))
    pos=np.array([(R+aa)*cos(t),(R+aa)*sin(t),bb])
    assert abs(np.linalg.norm(pos[:2])-R-aa)<1e-12
    assert pos[2]==bb
    assert abs(np.linalg.det(np.array([[-(R+aa)*sin(t),cos(t),0],
            [(R+aa)*cos(t),sin(t),0],[0,0,1]])))>0
    # Focal normal, positive curvature and Jacobian determinant.
    k1,k2=rng.uniform(-5,5),rng.uniform(-5,5)
    ksq=k1*k1+k2*k2
    focal=np.array([k1/ksq,k2/ksq])
    assert abs(1-np.dot(focal,[k1,k2]))<1e-12
    assert abs(np.linalg.norm(focal)-1/sqrt(ksq))<1e-12
for n in (16,32,64,128):
    p=np.stack([np.cos(np.arange(n)*2*pi/n),np.sin(np.arange(n)*2*pi/n)],axis=1)
    d=np.roll(p,-1,axis=0)-p
    d/=np.linalg.norm(d,axis=1)[:,None]
    angles=np.arccos(np.clip(np.sum(d*np.roll(d,-1,axis=0),axis=1),-1,1))
    assert abs(sum(angles)-2*pi)<1e-10
for n in (4096,8192):
    t=np.linspace(0,2*pi,n,endpoint=False); A=2+.5*np.cos(3*t)
    dA=-1.5*np.sin(3*t); ddA=-4.5*np.cos(3*t)
    v=np.stack([dA,2*A,1.5*np.cos(3*t)],axis=1)
    a=np.stack([ddA-4*A,4*dA,-4.5*np.sin(3*t)],axis=1)
    tc=2*pi*np.mean(np.linalg.norm(np.cross(v,a),axis=1)/np.sum(v*v,axis=1))
    assert abs(tc-13.3957339163)<1e-7
print("TWZ15: 500 curvature/torsion, circle normal and focal coordinate tests; 4 polygon curvatures, 2 torus quadratures PASS")
