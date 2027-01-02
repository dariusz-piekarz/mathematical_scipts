"""Finite exact checks for formal Padé equations and row convergence."""
from fractions import Fraction as F
from math import comb, factorial
n=0
def check(b):
    global n
    assert b
    n+=1
# Exact diagonal exp approximation vanishing orders.
for d in range(1,35):
    p=[F(comb(d,j)*factorial(2*d-j),factorial(2*d)) for j in range(d+1)]
    q=[(-1)**j*b for j,b in enumerate(p)]
    for k in range(2*d+1):
        a=sum(q[j]/factorial(k-j) for j in range(min(k,d)+1))
        check(a==(p[k] if k<=d else 0))
    check(q[0]==1)
    for j in range(d+1):check(0<=p[j]<=F(1,2**j*factorial(j)))
# One simple pole plus entire part: exact normalized denominators.
for m in range(1,50):
    a=1+F(1,factorial(m));b=1+F(1,factorial(m+1))
    q1=-b/a
    check(b+q1*a==0)
    check(0<=1+q1<=F(1,factorial(m)))
    if m>=4:check(1+q1<=F(1,2**m))
# Rational two-pole function and the exact fixed row after the polynomial part.
def solve(A,b):
    A=[list(map(F,row))+[F(v)] for row,v in zip(A,b)]
    for i in range(len(A)):
        k=next(k for k in range(i,len(A)) if A[k][i])
        A[k],A[i]=A[i],A[k];q=A[i][i];A[i]=[x/q for x in A[i]]
        for k in range(len(A)):
            if k!=i:
                q=A[k][i];A[k]=[x-q*y for x,y in zip(A[k],A[i])]
    return [row[-1] for row in A]
for z1,z2 in [(F(2),F(3)),(F(1),F(-2)),(F(3,2),F(5,2))]:
    a=[z1**(-k)+2*z2**(-k)+(1 if k==1 else 0) for k in range(41)]
    for m in range(3,35):
        q=solve([[a[m],a[m-1]],[a[m+1],a[m]]],[-a[m+1],-a[m+2]])
        check(q==[-1/z1-1/z2,1/(z1*z2)])
        check(a[m+1]+q[0]*a[m]+q[1]*a[m-1]==0)
        check(a[m+2]+q[0]*a[m+1]+q[1]*a[m]==0)
# Finite geometric remainder identity outside and inside the expansion disk.
for zeta in [F(1),F(2),F(-3,2)]:
    for m in range(15):
        for z in [F(1,5),F(3),F(-2),F(1,2)]:
            if z==zeta:continue
            Taylor=-sum(z**k/zeta**(k+1) for k in range(m+1))
            check(1/(z-zeta)-Taylor==(z/zeta)**(m+1)/(z-zeta))
# Exact zero of one-pole denominator and illustrative log coordinates.
for m in range(1,51):
    root=(1+F(1,factorial(m)))/(1+F(1,factorial(m+1)))
    check(root-1==F(m,factorial(m+1)+1))
from pathlib import Path
import re, mpmath as mp
ch=next((Path(__file__).resolve().parents[2]/'chapters/pl/approximation_theory').glob('21-*.tex'))
fig=ch.read_text().split(r'\begin{figure}')[-1]
coords=re.search(r'plot coordinates \{([^}]+)\}',fig).group(1)
pts=re.findall(r'\((\d+),(-?\d+\.\d+)\)',coords)
check(len(pts)==10)
mp.mp.dps=50
numeric=0
for ms,ys in pts:
    m=int(ms)
    val=mp.log10(mp.mpf(m)/(factorial(m+1)+1))
    assert abs(mp.mpf(ys)-val)<=mp.mpf('0.0000005')
    numeric+=1
print(f"TA-21: {n} exact assertions PASS")
print(f"TA-21: {numeric} high-precision figure coordinate checks PASS")
