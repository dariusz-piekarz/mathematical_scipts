"""Finite models for knot differential geometry, polygon shortening, and bridge scaling."""
from math import acos, cos, sin, sqrt, pi, isclose
from random import Random


def dot(a,b): return sum(x*y for x,y in zip(a,b))
def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(a,t): return tuple(t*x for x in a)
def norm(a): return sqrt(dot(a,a))
def unit(a): return scale(a,1/norm(a))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def angle(a,b): return acos(min(1,max(-1,dot(unit(a),unit(b)))))


def test_frenet_bishop():
    rng=Random(58)
    for _ in range(600):
        a,b=rng.uniform(.4,3),rng.uniform(-2,2)
        v=sqrt(a*a+b*b);s=rng.uniform(-3,3)
        K=a/v**2; tau=b/v**2
        def frame(s):
            t=s/v
            T=(-a*sin(t)/v,a*cos(t)/v,b/v)
            N=(-cos(t),-sin(t),0.)
            B=cross(T,N)
            theta=tau*s
            E1=sub(scale(N,cos(theta)),scale(B,sin(theta)))
            E2=plus(scale(N,sin(theta)),scale(B,cos(theta)))
            return T,N,B,E1,E2
        T,N,B,E1,E2=frame(s)
        assert isclose(dot(E1,E2),0,abs_tol=1e-12)
        assert norm(sub(cross(T,E1),E2))<1e-12
        h=1e-5
        plusf,minusf=frame(s+h),frame(s-h)
        der=[scale(sub(x,y),1/(2*h)) for x,y in zip(plusf,minusf)]
        assert norm(sub(der[0],scale(N,K)))<1e-8
        assert norm(sub(der[1],plus(scale(T,-K),scale(B,tau))))<1e-8
        assert norm(sub(der[2],scale(N,-tau)))<1e-8
        for Ei,Eid in zip((E1,E2),der[3:]):
            assert norm(plus(Eid,scale(T,dot(der[0],Ei))))<1e-8
    return 600


def test_polygon_shortening():
    rng=Random(581); checked=0
    for _ in range(1800):
        A,B,C,D=[tuple(rng.uniform(-2,2) for _ in range(3)) for _ in range(4)]
        u,v,w=sub(B,A),sub(C,B),sub(D,C)
        if abs(dot(u,cross(v,w)))<1e-6: continue
        z=plus(v,scale(w,rng.uniform(.05,.95)))
        assert angle(u,z)+angle(z,w)<angle(u,v)+angle(v,w)+1e-12
        checked+=1
    return checked


def tc_torus(N):
    r,R,p,q=.5,2.,2,3
    total=0.
    for i in range(N):
        t=2*pi*i/N
        A=R+r*cos(q*t);Ap=-r*q*sin(q*t);App=-r*q*q*cos(q*t)
        v=(Ap,p*A,r*q*cos(q*t));w=(App-p*p*A,2*p*Ap,-r*q*q*sin(q*t))
        total+=norm(cross(v,w))/dot(v,v)
    return 2*pi*total/N


def polygon_total(P):
    return sum(angle(sub(P[i],P[i-1]),sub(P[(i+1)%len(P)],P[i]))
               for i in range(len(P)))


def test_torus_bridge():
    c1,c2=tc_torus(4096),tc_torus(8192)
    assert isclose(c1,c2,abs_tol=1e-10)
    assert isclose(c1,13.3957339162683,abs_tol=1e-10)
    assert c1>4*pi
    # Regular polygons inscribed in the circle have exact turning 2pi.
    for n in range(3,103):
        points=[(cos(2*pi*i/n),sin(2*pi*i/n),0) for i in range(n)]
        assert isclose(polygon_total(points),2*pi,abs_tol=1e-10)
    # Flattening a polygon with no equal adjacent heights, each local
    # extremum contributes pi in the limit.
    rng=Random(582)
    for _ in range(400):
        n=rng.randrange(5,16)
        heights=list(range(n));rng.shuffle(heights)
        P=[(cos(2*pi*j/n),sin(2*pi*j/n),float(heights[j])) for j in range(n)]
        maxima=sum(heights[i]>heights[i-1] and heights[i]>heights[(i+1)%n] for i in range(n))
        Q=[(1e-5*x,1e-5*y,z) for x,y,z in P]
        assert abs(polygon_total(Q)-2*pi*maxima)<.001
    return 502


if __name__=='__main__':
    print(f'GW58: {test_frenet_bishop()} frame cases, {test_polygon_shortening()} shortening cases, {test_torus_bridge()} torus/bridge models')
