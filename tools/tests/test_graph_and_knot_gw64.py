"""Independent numerical/exact checks for ideal tetrahedra and the figure-eight cusp."""
import cmath
import math
from fractions import Fraction
from random import Random
from math import gcd
from test_graph_and_knot_gw20 import figure_eight_pairings

Z=complex(.5,math.sqrt(3)/2)
TAU=2j*math.sqrt(3)


class Eisenstein:
    """a+b*zeta, with zeta^2-zeta+1=0."""
    def __init__(self,a,b=0):self.a,self.b=Fraction(a),Fraction(b)
    def __add__(self,o):
        if not isinstance(o,Eisenstein):o=Eisenstein(o)
        return Eisenstein(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Eisenstein(-self.a,-self.b)
    def __sub__(self,o):return self+-o
    def __mul__(self,o):
        if not isinstance(o,Eisenstein):o=Eisenstein(o)
        a,b,c,d=self.a,self.b,o.a,o.b
        return Eisenstein(a*c-b*d,a*d+b*c+b*d)
    __rmul__=__mul__
    def inv(self):
        n=self.a*self.a+self.a*self.b+self.b*self.b
        return Eisenstein((self.a+self.b)/n,-self.b/n)
    def __truediv__(self,o):return self*o.inv()
    def __eq__(self,o):
        if not isinstance(o,Eisenstein):o=Eisenstein(o)
        return (self.a,self.b)==(o.a,o.b)


def exact_regular():
    z=Eisenstein(0,1);one=Eisenstein(1)
    assert (one-z).inv()==z
    assert (z-one)/z==z
    assert z*z*z*z*z*z==one
    assert (-4+2*z)/z==Eisenstein(-2,4)
    assert -(z.inv()+(one-z).inv())==Eisenstein(-1)
    assert 2*(z.inv()-(one-z).inv())==Eisenstein(2,-4)
    return 6


def simpson(f,n=20000):
    total=f(0.0)+f(1.0)
    total+=4*math.fsum(f(k/n) for k in range(1,n,2))
    total+=2*math.fsum(f(k/n) for k in range(2,n,2))
    return total/(3*n)


def lob(theta):
    # t=theta*s^2 makes the logarithmic endpoint integrable and continuous.
    if theta==0 or theta==math.pi:return 0.0
    return simpson(lambda s: -2*theta*s*math.log(2*math.sin(theta*s*s)) if s else 0.0)


def wedge(a):
    # r integration first; phi=a(1-s^2) controls endpoint.
    def f(s):
        if not s:return 0.0
        phi=a*(1-s*s)
        inside=math.sin(a+phi)*math.sin(a*s*s)/(math.cos(phi)**2)
        return -a*s*math.log(inside)
    return simpson(f)


def volume_checks():
    for a in (.12,.42,.8,math.pi/3,1.3,1.55):
        assert abs(lob(a)-wedge(a))<2e-7
        assert abs(lob(a)+lob(math.pi-a))<2e-7
    v=6*lob(math.pi/3)
    # Independent Fourier-series evaluation: paired terms and O(N^-2) tail.
    series=6*math.sqrt(3)/4*math.fsum(
        1/(3*k+1)**2-1/(3*k+2)**2 for k in range(100000))
    assert abs(v-series)<2e-7,(v,series)
    assert abs(series-2.0298832128193)<1e-9
    return 14


def shapes(x):
    return x,1/(1-x),(x-1)/x


def y_from_x(x):
    q=cmath.sqrt(1-4/(x*(1-x)))
    return min(((1+q)/2,(1-q)/2),key=lambda y:abs(y-Z))


def local(x):
    y=y_from_x(x)
    yp=-(1-2*x)*y*(1-y)/(x*(1-x)*(1-2*y))
    u=cmath.log(y*(1-x))
    v=cmath.log(x*x*(1-x)**2)
    up=yp/y-1/(1-x)
    vp=2/x-2/(1-x)
    return y,u,v,up,vp


def dehn_checks():
    rng=Random(64); count=0
    for _ in range(76):
        p,q=rng.randrange(-130,-25),rng.randrange(27,95)
        if gcd(p,q)!=1:continue
        C=p+q*TAU
        x=Z-2j*math.pi/C
        for _ in range(12):
            y,u,v,up,vp=local(x)
            residual=p*u+q*v-2j*math.pi
            if abs(residual)<1e-12:break
            x-=residual/(p*up+q*vp)
        y,u,v,up,vp=local(x)
        assert abs(p*u+q*v-2j*math.pi)<1e-10
        assert x.imag>0 and y.imag>0
        assert abs(x*(1-x)*y*(1-y)-1)<1e-12
        z=(x-1)/x; w=(y-1)/y
        a,b,c=shapes(z);d,e,f=shapes(w)
        assert abs(a*b*b*d*e*e-1)<1e-10
        assert abs(a*c*c*d*f*f-1)<1e-10
        assert abs(sum(cmath.phase(t) for t in (a,b,b,d,e,e))-2*math.pi)<1e-10
        assert abs(sum(cmath.phase(t) for t in (a,c,c,d,f,f))-2*math.pi)<1e-10
        assert abs(u-2j*math.pi/C)*abs(C)**2<100
        count+=1
    assert count>30
    return count


if __name__=="__main__":
    n=figure_eight_pairings()+exact_regular()+volume_checks()+dehn_checks()
    print(f"GW64: {n} exact or independently integrated/numerically checked groups PASS")
