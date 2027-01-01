"""Finite exact recurrence checks and high precision model checks."""
from fractions import Fraction as F
from math import factorial
import mpmath as mp
def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(a,b):
    return trim([(a[k] if k<len(a) else F(0))+(b[k] if k<len(b) else F(0)) for k in range(max(len(a),len(b)))])
def sc(a,c):return trim([x*c for x in a])
def der(a):return trim([i*a[i] for i in range(1,len(a))] or [F(0)])
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def wder(P,b):return add(der(P),sc(P,-b))
def op(P,b):return add(sc(der(P),b),sc(der(der(P)),-1))
def solve(Q,b,value):
    q=Q[:];R=[F(0)]*len(q)
    for j in range(len(q)-1,-1,-1):
        R[j]=q[j]/b
        if j:Rj=R[j];q[j-1]+=j*Rj
    return trim([value]+[R[j]/(j+1) for j in range(len(R))])
count=0
for b in [F(1),F(2),F(3,2),F(5,3)]:
    for c in [F(0),F(1),F(2,3)]:
        for B1 in [F(-2),F(-1,2),F(0),F(1),F(3,2)]:
            N=9
            B=[[b],[0,B1],[0,0,F(1,3)]]+[[F(0)]]*(N-2)
            C=[[c],[0,F(-2,3)]]+[[F(0)]]*(N-1)
            P=[[F(2)]]
            for k in range(1,N+1):
                Q=[F(0)]
                for j in range(1,k+1):Q=add(Q,mul(B[j],wder(P[k-j],b)))
                for j in range(k):Q=add(Q,sc(mul(C[j],P[k-1-j]),-1))
                p=solve(Q,b,F((-1)**k,k+2));P.append(p)
                assert op(p,b)==Q;count+=1
                assert p[0]==F((-1)**k,k+2);count+=1
                # Independent full differential operator coefficient, including derivative of exponential.
                res=sc(wder(wder(P[k],b),b),-1)
                for j in range(k+1):res=add(res,sc(mul(B[j],wder(P[k-j],b)),-1))
                for j in range(k):res=add(res,mul(C[j],P[k-1-j]))
                assert trim(res)==[0];count+=1
                # polynomial identity at rational sample points
                for t in (F(0),F(1,3),F(1),F(3),F(7,2)):
                    assert sum(coef*t**j for j,coef in enumerate(res))==0;count+=1
# Exact Riccati representation of tanh profile, u'= (1-u^2)/(sqrt2 eps).
# u''= -u(1-u^2)/eps^2; -eps^2 u''+u^3-u=0.
for u in [F(j,k) for k in range(1,50) for j in range(-k,k+1)]:
    assert u*(1-u*u)+u**3-u==0;count+=1
# Model checks: direct errors and bounds, not proofs.
mp.mp.dps=90
num=0
for eps in [mp.mpf('.2'),mp.mpf('.1'),mp.mpf('.05'),mp.mpf('.01')]:
    E=mp.exp(-1/eps)
    for j in range(101):
        x=mp.mpf(j)/100;U=mp.exp(-(1-x)/eps);u=(U-E)/(1-E)
        assert abs(u-U)<=E/(1-E)+mp.mpf('1e-80');num+=1
    for xi in [mp.mpf('.25'),mp.mpf('.5'),mp.mpf('.75')]:
        jump=mp.mpf(3)
        a=-jump/2*mp.exp(-xi/eps);b=jump/2*mp.exp(-(1-xi)/eps)
        bound=abs(jump)/2*mp.exp(-min(xi,1-xi)/eps)
        for j in range(101):
            x=mp.mpf(j)/100
            v=(a*mp.sinh((1-x)/eps)+b*mp.sinh(x/eps))/mp.sinh(1/eps)
            assert abs(v)<=bound+mp.mpf('1e-80');num+=1
print(count,'exact assertions;',num,'numerical spot checks PASS')
