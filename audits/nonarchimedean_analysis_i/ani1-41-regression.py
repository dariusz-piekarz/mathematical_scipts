"""Finite exact regressions; analytic claims proved in ANI1-41."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random
n=0
def check(x):
 global n
 assert x
 n+=1
I=(Q(1),Q(0),Q(0),Q(1));Z=(Q(0),)*4
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sc(c,x):return tuple(c*a for a in x)
def mm(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def sprod(A,B,N):
 out=[]
 for k in range(N):
  v=Z
  for j in range(k+1):
   if j<len(A) and k-j<len(B):v=add(v,mm(A[j],B[k-j]))
  out.append(v)
 return out
def formal_exp(D,N):
 v=[I]+[Z]*(N-1);res=v.copy()
 for j in range(1,N):
  v=sprod(v,D,N)
  res=[add(x,sc(Q(1,factorial(j)),y)) for x,y in zip(res,v)]
 return res
def rec(A,N):
 u=[I]
 for k in range(N-1):
  v=Z
  for j in range(min(len(A),k+1)):v=add(v,mm(A[j],u[k-j]))
  u.append(sc(Q(1,k+1),v))
 return u
rng=Random(141)
N=8
# Constant coefficients, exact matrix exponential identity.
for _ in range(300):
 A=tuple(Q(rng.randint(-3,3)) for j in range(4))
 E=rec([A],N);Em=rec([sc(-1,A)],N)
 check(sprod(E,Em,N)==[I]+[Z]*(N-1))
 check(E==formal_exp([Z,A],N))
# Variable coefficients: recurrence, Peano--Baker iterated primitive,
# and inverse coefficient recursion.
for _ in range(200):
 A=[tuple(Q(rng.randint(-3,3)) for j in range(4)) for i in range(3)]
 U=rec(A,N)
 # Abel--Liouville: determinant compared coefficientwise with
 # scalar equation v'=tr(A)v, v(0)=1.
 det=[sum(U[j][0]*U[k-j][3]-U[j][1]*U[k-j][2] for j in range(k+1)) for k in range(N)]
 tr=[u[0]+u[3] for u in A]
 D=[Q(1)]
 for k in range(N-1):
  D.append(sum(tr[j]*D[k-j] for j in range(min(len(tr),k+1)))/Q(k+1))
 check(det==D)
 T=[I]+[Z]*(N-1);sumT=T.copy()
 for k in range(1,N):
  T=[Z]+[sc(Q(1,j+1),x) for j,x in enumerate(sprod(A,T,N-1))]
  sumT=[add(x,y) for x,y in zip(sumT,T)]
 check(sumT==U)
 inv=[I]
 for k in range(1,N):
  v=Z
  for j in range(1,k+1):v=add(v,mm(U[j],inv[k-j]))
  inv.append(sc(-1,v))
 check(sprod(U,inv,N)==[I]+[Z]*(N-1))
 check(sprod(inv,U,N)==[I]+[Z]*(N-1))
 # inhomogeneous equation with matrix right-hand side (columnwise)
 B=[tuple(Q(rng.randint(-4,4)) for j in range(4)) for i in range(3)]
 Y0=tuple(Q(rng.randint(-2,2)) for j in range(4))
 Qser=sprod(inv,B,N-1)
 C=[Y0]+[sc(Q(1,j+1),x) for j,x in enumerate(Qser)]
 Y=sprod(U,C,N)
 lhs=[sc(j+1,Y[j+1]) for j in range(N-1)]
 rhs=sprod(A,Y,N-1)
 for j in range(N-1):
  check(lhs[j]==add(rhs[j],B[j] if j<len(B) else Z))
# Commuting variable matrices.
for _ in range(120):
 A0=tuple(Q(rng.randint(-2,2)) for j in range(4));A=[add(sc(Q(rng.randint(-2,2)),I),sc(Q(rng.randint(-2,2)),A0)) for k in range(3)]
 D=[Z]+[sc(Q(1,k+1),v) for k,v in enumerate(A)]
 check(formal_exp(D,N)==rec(A,N))
P=(0,1,0,0);R=(0,0,1,0)
U=rec([P,R],N);E=formal_exp([Z,P,sc(Q(1,2),R)],N)
check(add(U[3],sc(-1,E[3]))==sc(Q(1,12),add(mm(R,P),sc(-1,mm(P,R)))))
check(U!=E)
# Bessel: coefficients, Wronskian from xFνF'− etc.
for num,den in product(range(-19,20),range(2,9)):
 nu=Q(num,den)
 if nu.denominator==1:continue
 L=12
 def coeff(sig):
  a=[Q(1)]
  for i in range(1,L):
   a.append(-a[-1]/(4*i*(i+sig)))
   check(4*i*(i+sig)*a[-1]+a[-2]==0)
  return a
 a=coeff(nu);b=coeff(-nu)
 for k in range(L):
  w=sum((a[j]*b[k-j]*(-2*nu+2*(k-j)-2*j) for j in range(k+1)),Q(0))
  check(w==(-2*nu if k==0 else 0))
# Airy: actual recurrence and Wronskian coefficient identity.
L=40
def airy(j):
 a=[Q(0)]*L;a[j]=Q(1)
 for k in range(j+3,L,3):a[k]=a[k-3]/(k*(k-1))
 for k in range(L-2):check((k+2)*(k+1)*a[k+2]==(a[k-1] if k else 0))
 return a
a=airy(0);b=airy(1)
for k in range(L-1):
 w=sum((a[j]*(k-j+1)*b[k-j+1]-(j+1)*a[j+1]*b[k-j] for j in range(k+1)),Q(0))
 check(w==(1 if k==0 else 0))
print(f'{n} exact assertions PASS')
