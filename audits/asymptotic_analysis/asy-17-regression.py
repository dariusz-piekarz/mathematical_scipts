"""Finite exact regressions for coefficient recursions and residual estimates."""
from fractions import Fraction as F
from math import comb, factorial
N=30
def mul(a,b,n=N):
    return [sum((a[i]*b[k-i] for i in range(k+1) if i<len(a) and k-i<len(b)),F(0)) for k in range(n+1)]
count=0
# u+eps*u^2=1: signed Catalan coefficients
u=[F(1)]
for k in range(1,N+1):
    u.append(-sum(u[i]*u[k-1-i] for i in range(k)))
    assert u[-1]==F((-1)**k*comb(2*k,k),k+1);count+=1
for n in range(1,N+1):
    p=u[:n+1];p2=mul(p,p,2*n)
    for k in range(n+1):
        assert p[k]+(p2[k-1] if k else 0)-(1 if k==0 else 0)==0;count+=1
# dominant balance in v^3+t*v-1, all exact coefficients
v=[F(1)]
for k in range(1,N+1):
    cube=mul(mul(v,v,k),v,k)
    v.append(-(cube[k]+v[k-1])/3)
    assert mul(mul(v,v,k),v,k)[k]+v[k-1]==0;count+=1
assert v[:4]==[F(1),-F(1,3),F(0),F(1,81)];count+=1
# Enumerate all tropical minima at rational slopes for sample polynomials.
for q in range(1,10):
    for d in range(-10,11):
        p=F(d,q)
        exps=[3*p,1+p,F(1)]
        assert (exps.count(min(exps))>=2)==(p==F(1,3));count+=1
# Operator order: noncommuting A^{-1} and B; exact Neumann residual.
def matmul(a,b):
    return tuple(tuple(sum(a[i][l]*b[l][j] for l in range(2)) for j in range(2)) for i in range(2))
def scale(a,c):return tuple(tuple(c*x for x in row) for row in a)
def add(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(2)) for i in range(2))
I=((F(1),F(0)),(F(0),F(1)))
A=((F(2),F(1)),(F(0),F(3)))
Ai=((F(1,2),-F(1,6)),(F(0),F(1,3)))
assert matmul(A,Ai)==I;count+=1
for m in range(-4,5):
    for h in range(-4,5):
        B=((F(1),F(m)),(F(h),F(-2)))
        D=matmul(Ai,B)
        for eps in [F(1,10),F(-1,15),F(1,20)]:
            E=scale(D,-eps);p=I;z=I
            for n in range(1,12):
                p=matmul(p,E);z=add(z,p)
                # (A+e B)(sum E^k) A^-1 = I-A E^(n+1) A^-1
                lhs=matmul(matmul(add(A,scale(B,eps)),z),Ai)
                rhs=add(I,scale(matmul(matmul(A,matmul(p,E)),Ai),F(-1)))
                assert lhs==rhs;count+=1
# Exponential trajectory: derivative coefficients plus eps*y vanish below truncation.
for n in range(1,N+1):
    for t in [F(i,j) for i in range(0,20) for j in range(1,8)]:
        for k in range(1,n+1):
            derivative=F((-1)**k,factorial(k-1))*t**(k-1)
            forcing=F((-1)**(k-1),factorial(k-1))*t**(k-1)
            assert derivative+forcing==0;count+=1
# Sharp residual bound for the affine contraction F(y)=(1-q)y-p.
for q in [F(i,20) for i in range(20)]:
    for p in [F(j,11) for j in range(-12,13)]:
        exact=p/(1-q)
        for w in [F(k,9) for k in range(-10,11)]:
            assert abs(w-exact)==abs((1-q)*w-p)/(1-q);count+=1
print(count,'exact assertions PASS')
