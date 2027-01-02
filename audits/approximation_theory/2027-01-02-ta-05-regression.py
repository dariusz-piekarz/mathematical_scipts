"""Finite exact tests of moments and kernel normalizations."""
from fractions import Fraction as Q
from math import comb, factorial
import sympy as sp
checks=0
def check(x):
    global checks
    assert x
    checks+=1

# Exact symbolic derivatives of probability generating functions at one.
x,z=sp.symbols('x z', nonnegative=True);n=sp.symbols('n',integer=True,positive=True)
for F,target in [(sp.exp(n*x*(z-1)),n*n*x*x),((1+x-x*z)**(-n),n*(n+1)*x*x)]:
    check(sp.simplify(F.subs(z,1)-1)==0)
    check(sp.simplify(sp.diff(F,z).subs(z,1)-n*x)==0)
    check(sp.simplify(sp.diff(F,z,2).subs(z,1)-target)==0)
# Combinatorial coefficients of negative binomial generating function, exact finite convolution.
for n in range(1,13):
    a=[1]*41
    for _ in range(n-1):a=[sum(a[:k+1]) for k in range(41)]
    for k in range(41):check(a[k]==comb(n+k-1,k))
# Exact moment and normalization identities for Kantorovich and Durrmeyer.
for n in range(1,41):
    for k in range(n+1):
        for r in range(3):
            integ=Q(comb(n,k)*factorial(k+r)*factorial(n-k),factorial(n+r+1))*(n+1)
            target=[Q(1),Q(k+1,n+2),Q((k+1)*(k+2),(n+2)*(n+3))][r]
            check(integ==target)
        a=Q(k,n+1);b=Q(k+1,n+1)
        check((n+1)*(b-a)==1)
        check(Q(n+1,2)*(b*b-a*a)==Q(2*k+1,2*(n+1)))
        check(Q(n+1,3)*(b**3-a**3)==Q(3*k*k+3*k+1,3*(n+1)**2))
    for i in range(31):
        x=Q(i,30);w=x*(1-x);p=[Q(comb(n,k))*x**k*(1-x)**(n-k) for k in range(n+1)]
        m1=sum(q*Q(2*k+1,2*(n+1)) for k,q in enumerate(p));m2=sum(q*Q(3*k*k+3*k+1,3*(n+1)**2) for k,q in enumerate(p))
        d1=sum(q*Q(k+1,n+2) for k,q in enumerate(p));d2=sum(q*Q((k+1)*(k+2),(n+2)*(n+3)) for k,q in enumerate(p))
        check(m1==(n*x+Q(1,2))/(n+1));check(m2-2*x*m1+x*x==(n*w+Q(1,12)+(Q(1,2)-x)**2)/(n+1)**2)
        check(d1==(n*x+1)/(n+2));check(d2==(n*(n-1)*x*x+4*n*x+2)/((n+2)*(n+3)))
        check(d2-2*x*d1+x*x==(2+(2*n-6)*w)/((n+2)*(n+3)))
        check(abs(m1-x)<=Q(1,2*(n+1)));check(abs(d1-x)<=Q(1,n+2))
# weighted moment ratios on halfline.
for n in range(1,11):
    for i in range(1001):
        x=Q(i,10);rho=1+x*x
        check((rho+x/n)/rho<=1+Q(2,n));check((rho+x*(1+x)/n)/rho<=1+Q(2,n))
# Step-function illustration: exact coefficients from the defining
# integrals, reflection identity, midpoint and all plotted ordinates.
from pathlib import Path
import re
def step_coeffs(n, kind):
    if kind=='K':
        return [(n+1)*max(Q(0),min(Q(1,2),Q(k+1,n+1))-Q(k,n+1)) for k in range(n+1)]
    return [(n+1)*comb(n,k)*sum(Q((-1)**j*comb(n-k,j),(k+j+1)*2**(k+j+1)) for j in range(n-k+1)) for k in range(n+1)]
def step_value(a,x):
    n=len(a)-1
    return sum(c*comb(n,k)*x**k*(1-x)**(n-k) for k,c in enumerate(a))
for n in range(1,21):
    for kind in ('K','D'):
        a=step_coeffs(n,kind)
        for k in range(n+1):check(0<=a[k]<=1 and a[k]+a[n-k]==1)
        check(step_value(a,Q(1,2))==Q(1,2))
chapter=next((Path(__file__).resolve().parents[2]/'chapters/pl/approximation_theory').glob('05-*.tex'))
fig=chapter.read_text().split(r'\begin{figure}')[-1]
curves=re.findall(r'plot coordinates \{([^}]+)\}',fig)
check(len(curves)==3)
for curve,(n,kind) in zip(curves,((16,'K'),(16,'D'),(4,'D'))):
    a=step_coeffs(n,kind)
    pts=re.findall(r'\((\d+\.\d+),(\d+\.\d+)\)',curve)
    check(len(pts)==81)
    for i,(xs,ys) in enumerate(pts):
        x=Q(xs)
        check(x==Q(i,80))
        check(abs(Q(ys)-step_value(a,x))<=Q(1,2000000))
print(f'TA-05: {checks} exact assertions PASS')
