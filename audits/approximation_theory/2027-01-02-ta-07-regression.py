"""Finite exact regressions for interpolation derivative and sharpness examples."""
from fractions import Fraction as Q
from itertools import product
import sympy as sp
checks=0
def check(x):
    global checks
    assert x
    checks+=1
# Exact Riesz formula for n=1,2,3, all frequencies including both endpoints.
for n in (1,2,3):
    ts=[sp.pi*sp.Rational(2*j-1,2*n) for j in range(1,2*n+1)]
    cs=[sp.simplify(sp.Rational((-1)**(j-1),4*n)/sp.sin(t/2)**2) for j,t in enumerate(ts,1)]
    check(sp.simplify(sum((-1)**(j-1)*c for j,c in enumerate(cs,1))-n)==0)
    for k in range(-n,n+1):
        re=sp.simplify(sum(c*sp.cos(k*t) for c,t in zip(cs,ts)))
        im=sp.simplify(sum(c*sp.sin(k*t) for c,t in zip(cs,ts))-k)
        check(re==0 and im==0)
# Chebyshev recurrence and sharp endpoint derivatives checked exactly.
x=sp.symbols('x');T=[sp.Integer(1),x]
for n in range(1,36):T.append(sp.expand(2*x*T[n]-T[n-1]))
for n in range(1,37):
    check(T[n].subs(x,1)==1);check(T[n].subs(x,-1)==(-1)**n);check(sp.diff(T[n],x).subs(x,1)==n*n)
# Exact rational majorants in the sign proof of Lagrange derivatives.
for n in range(2,121):
    check(sum(Q(1,3*i*i-1) for i in range(1,n+1))<1)
    for i in range(1,n+1):
        d=Q(2,3*n*n);b=Q(2*i*i,n*n)
        check(d/(b-d)==Q(1,3*i*i-1))
# Direct Lagrange sign at Chebyshev nodes for n=2,3,4,6, x rational close to right end.
for n in (2,3,4,6):
    xs=[sp.simplify(sp.cos(sp.pi*sp.Rational(j,n))) for j in range(n+1)]
    for k in range(n+1):
        L=sp.prod((x-xs[i])/(xs[k]-xs[i]) for i in range(n+1) if i!=k)
        for a in range(6):
            v=sp.simplify(((-1)**k*sp.diff(L,x)).subs(x,1-sp.Rational(a,20*n*n)))
            check(v.is_positive)
# Exact algebraic normalized kernel: convolve uniform discrete autocorrelation coefficients.
for m in range(1,13):
    c={k:Q(m-abs(k),m*m) for k in range(-m+1,m)};d={}
    for i,j in product(c,repeat=2):d[i+j]=d.get(i+j,Q(0))+c[i]*c[j]
    check(sum(d.values())==1);check(all(d[k]==d[-k] for k in d));check(max(d)==2*(m-1))
    poly=sp.Poly(sum((2 if k else 1)*sp.Rational(d[k].numerator,d[k].denominator)*T[k] for k in range(2*m-1)),x)
    check(poly.eval(1)==1);check(poly.degree()<=2*(m-1))
    for j in range(-40,41):
        v=poly.eval(sp.Rational(j,40));check(0<=v<=1)
    if m==2:check(sp.expand(poly.as_expr()-(1+x)**2/4)==0)
# Figure: algebraic ordinates checked by Chebyshev recurrence over Q,
# trigonometric ordinates independently checked with 50-digit arithmetic.
from pathlib import Path
import re, mpmath as mp
chapter=next((Path(__file__).resolve().parents[2]/'chapters/pl/approximation_theory').glob('07-*.tex'))
curves=re.findall(r'plot coordinates \{([^}]+)\}',chapter.read_text().split(r'\begin{figure}')[-1])
check(len(curves)==2)
pattern=r'\((\d+\.\d+),(\d+\.\d+)\)'
for us,ys in re.findall(pattern,curves[1]):
    u,y=Q(us),Q(ys);xx=1-u
    t=[Q(1),xx]
    for j in range(1,7):t.append(2*xx*t[j]-t[j-1])
    val=(Q(8,64)+sum(Q(2*(8-j),64)*t[j] for j in range(1,8)))**2
    check(abs(y-val)<=Q(1,2000000))
mp.mp.dps=50
numeric=0
for us,ys in re.findall(pattern,curves[0]):
    u,y=mp.mpf(us),mp.mpf(ys)
    val=mp.mpf(1) if u==0 else (mp.sin(4*u)/(8*mp.sin(u/2)))**4
    assert abs(y-val)<=mp.mpf('0.0000005')
    numeric+=1
print(f'TA-07: {checks} exact assertions PASS')
print(f'TA-07: {numeric} high-precision figure coordinate checks PASS')
