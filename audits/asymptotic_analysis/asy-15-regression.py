"""Finite exact regressions; numerical spot checks are separate from proofs."""
from fractions import Fraction as F
from math import comb, factorial
import mpmath as mp
N=12
B=[F(1)]
for n in range(1,N+2):
    B.append(-sum(F(comb(n+1,k))*B[k] for k in range(n))/F(n+1))
def bp(n,x):
    return sum(comb(n,k)*B[k]*x**(n-k) for k in range(n+1))
def d(n,a,b):
    return (-1)**(n+1)*(bp(n+1,a)-bp(n+1,b))/F(n*(n+1))
count=0
for a in [F(i,j) for i in range(-9,10) for j in range(1,7)]:
    for n in range(1,N+1):
        # algebraic shifted coefficient from the distinct binomial expansion
        s=(-1)**(n+1)*(a**(n+1)/F(n*(n+1))-a**n/F(2*n))
        for k in range(2,n+2,2):
            s+=(-1)**(n+1)*B[k]*comb(n-1,k-2)*a**(n+1-k)/F(k*(k-1))
        assert s==(-1)**(n+1)*bp(n+1,a)/F(n*(n+1));count+=1
        # exact gamma recurrence log Gamma(z+a+1)-log Gamma(z+a)
        assert d(n,a+1,a)==(-1)**(n+1)*a**n/F(n);count+=1
for a in [F(i,j) for i in range(-6,7) for j in range(1,5)]:
    for k in range(1,8):
        ds=[F(0)]+[d(n,a+k,a) for n in range(1,N+1)]
        cs=[F(1)]
        for n in range(1,N+1):
            cs.append(sum(l*ds[l]*cs[n-l] for l in range(1,n+1))/n)
        # Exact identity Gamma(z+a+k)/Gamma(z+a)=product of k linear factors
        poly=[F(1)]+[F(0)]*N
        for j in range(k):
            poly=[poly[0]]+[poly[l]+(a+j)*poly[l-1] for l in range(1,N+1)]
        for c,p in zip(cs,poly):
            assert c==p;count+=1
for n in range(1,70):
    u=F(1);v=F(1)
    for k in range(1,n+1):
        u*=-k;v*=F(1,2)-k
        assert u==(-1)**k*factorial(k);count+=1
        assert v==F((-1)**k*factorial(2*k),4**k*factorial(k));count+=1
# Exact differentiation of (1-y^2) exp(-y^2/2): (y^3-3y) exp(...)
p=[F(1),F(0),F(-1)]
q=[F(0)]*4
for i in range(1,len(p)):q[i-1]+=i*p[i]
for i in range(len(p)):q[i+1]-=p[i]
assert q==[0,-3,0,1];count+=1
# Exact Gaussian moments under integration by parts.
mom=[F(1),F(0)]
for j in range(2,31):mom.append((j-1)*mom[j-2])
for j in range(0,20):
    assert (mom[j+3]/3-mom[j+1]) == F(j-1,3)*mom[j+1];count+=1
# Numerical spot checks independent from symbolic coefficients.
mp.mp.dps=75
numeric=0
for a in [mp.mpf(100),mp.mpf(400),mp.mpf(1600)]:
    for tau in [-4,-2,-1,0,1,2,4]:
        p=mp.gammainc(a,0,a+tau*mp.sqrt(a),regularized=True)
        phi=mp.exp(-mp.mpf(tau)**2/2)/mp.sqrt(2*mp.pi)
        normal=(1+mp.erf(tau/mp.sqrt(2)))/2
        approx=normal+(1-tau*tau)*phi/(3*mp.sqrt(a))
        assert abs(p-approx)*a<mp.mpf('.3');numeric+=1
for a in [100,400,1600]:
    for b in [mp.mpf('.5'),mp.mpf(1),mp.mpf('2.5')]:
        for s in [mp.mpf('0'),mp.mpf('.5'),mp.mpf(1),mp.mpf(3),mp.mpf(6)]:
            p=mp.betainc(a,b,0,1-s/a,regularized=True)
            approx=mp.gammainc(b,s,mp.inf,regularized=True)
            assert abs(p-approx)*a<4;numeric+=1
print(count,'exact assertions; ',numeric,'numerical spot checks PASS')
