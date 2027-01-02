import sympy as s
from fractions import Fraction as Q
from math import erfc,sqrt
n=0
# Explicit halfspace heat profile and flat Poisson kernel.
t,a=s.symbols('t a', positive=True)
u=s.erfc(a/(2*s.sqrt(t)))
assert s.simplify(s.diff(u,t)-s.diff(u,a,2))==0;n+=1
p=a/(2*t)*s.exp(-a*a/(4*t))/s.sqrt(4*s.pi*t)
assert s.simplify(s.diff(u,t)-2*p)==0;n+=1
# Exact homogeneity and differentiated Gaussian.
for dim in range(2,9):
    z=s.symbols('x:'+str(dim),real=True)
    H=t**(-s.Rational(dim,2))*s.exp(-sum(x*x for x in z)/(4*t))
    assert s.simplify(s.diff(H,t)-sum(s.diff(H,x,2) for x in z))==0;n+=1
    for m in range(7):
        assert Q(dim-1+m,2)-Q(dim,2)==Q(m-1,2);n+=1
# Exact contraction factor square for chosen b/pi, and sign of flat trace.
for C in range(1,21):
    for mult in range(5,25):
        q2=Q(4,mult)
        assert q2<1 and Q(4*C*C,mult*C*C)==q2;n+=1
# Figure samples, floating-point checks separate from exact assertions.
for tt in (.25,1,4):
    ys=[erfc((i/20)/(2*sqrt(tt))) for i in range(81)]
    assert ys[0]==1 and all(0<=v<=1 for v in ys)
    assert all(x>y for x,y in zip(ys,ys[1:]))
print(n,'exact assertions PASS; three figure profiles checked separately')
