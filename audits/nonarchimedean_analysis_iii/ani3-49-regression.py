"""Finite exact Laurent models for the LC complex operator chapter."""
from fractions import Fraction as Q
from random import Random
from itertools import product
from math import inf
rng=Random(349);checks=0
def check(x):
 global checks
 assert x
 checks+=1
# Gaussian rational coefficients; finite Laurent polynomials.
def addc(a,b):return (a[0]+b[0],a[1]+b[1])
def mulc(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(a,b):
 z=a.copy()
 for e,c in b.items():z[e]=addc(z.get(e,(Q(0),Q(0))),c)
 return {e:c for e,c in z.items() if c!=(0,0)}
def neg(a):return {e:(-c[0],-c[1]) for e,c in a.items()}
def mul(a,b):
 z={}
 for e,c in a.items():
  for f,d in b.items():z[e+f]=addc(z.get(e+f,(Q(0),Q(0))),mulc(c,d))
 return {e:c for e,c in z.items() if c!=(0,0)}
def conj(a):return {e:(c[0],-c[1]) for e,c in a.items()}
def val(a):return min(a,default=inf)
def realpos(a):return all(y==0 for x,y in a.values()) and (not a or a[min(a)][0]>0)
def const(c):return {0:(Q(c),Q(0))} if c else {}
def summ(seq):
 z={}
 for a in seq:z=add(z,a)
 return z
def sample():
 z={}
 for e in rng.sample(range(-3,4),2):
  c=(Q(rng.randint(-3,3)),Q(rng.randint(-3,3)))
  if c!=(0,0):z[e]=c
 return z

def dot(x,y):return summ(mul(a,conj(b)) for a,b in zip(x,y))
def mstar(A):return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]
def mm(A,B):return [[summ(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def mv(A,x):return [summ(mul(a,b) for a,b in zip(row,x)) for row in A]
def mval(A):return min(val(a) for row in A for a in row)
for _ in range(500):
 x=[sample() for i in range(4)];y=[sample() for i in range(4)]
 xx=dot(x,x); xy=dot(x,y)
 check(realpos(xx))
 check(val(xx)==2*min(map(val,x)))
 check(xy==conj(dot(y,x)))
 check(val(xy)>=min(map(val,x))+min(map(val,y)))
 A=[[sample() for j in range(4)] for i in range(4)]
 B=[[sample() for j in range(4)] for i in range(4)]
 S=mstar(A);C=mm(S,A)
 check(mstar(S)==A)
 check(mstar(mm(A,B))==mm(mstar(B),S))
 check(mval(S)==mval(A))
 check(mval(C)==2*mval(A))
 check(dot(mv(A,x),y)==dot(x,mv(S,y)))
 check(dot(mv(C,x),x)==dot(mv(A,x),mv(A,x)))
 check(realpos(dot(mv(C,x),x)))
 # finite principal section remains positive
 N=rng.randint(1,4);CN=[r[:N] for r in C[:N]]
 check(realpos(dot(mv(CN,x[:N]),x[:N])))
 # exact compression error measured by minimum coefficient valuation off the square
 E=[[a if max(i,j)>=N else {} for j,a in enumerate(row)] for i,row in enumerate(A)]
 check(mval(E)==min((val(a) for i,row in enumerate(A) for j,a in enumerate(row) if max(i,j)>=N),default=inf))
 check(realpos(dot([a for row in A for a in row],[a for row in A for a in row])))
 check(val(dot([a for row in A for a in row],[a for row in A for a in row]))==2*mval(A))
# Rational unit vectors and exact rank-one projections
for a,b in product(range(-15,16),repeat=2):
 if not (a or b):continue
 d=a*a+b*b
 P=[[const(Q(a*a,d)),const(Q(a*b,d))],[const(Q(a*b,d)),const(Q(b*b,d))]]
 check(mm(P,P)==P)
 check(mstar(P)==P)
 check(mval(P)==0)
 x=[sample(),sample()];px=mv(P,x)
 qx=[add(u,neg(v)) for u,v in zip(x,px)]
 check(dot(px,qx)=={})
 check(val(dot(x,x))==min(val(dot(px,px)),val(dot(qx,qx))))
# finite Bessel square sums: real numbers decay in ordinary modulus, never v.
for n in range(1,200):
 a=[Q(1,2**j) for j in range(1,n+1)]
 check(sum(a)==1-Q(1,2**n))
 check(all(val(const(c))==0 for c in a))
# metric separation in residue field
for m,n in product(range(20),repeat=2):
 if m!=n:check(val(const(m-n))==0)
# Exact positive square roots in a rational orthonormal diagonalization.
for a,b in product(range(-4,5),repeat=2):
 if not (a or b):continue
 d=a*a+b*b
 P=[[const(Q(a*a,d)),const(Q(a*b,d))],[const(Q(a*b,d)),const(Q(b*b,d))]]
 I=[[const(int(i==j)) for j in range(2)] for i in range(2)]
 QP=[[add(I[i][j],neg(P[i][j])) for j in range(2)] for i in range(2)]
 for r,s in product(range(4),repeat=2):
  B=[[add(mul(const(r),P[i][j]),mul(const(s),QP[i][j])) for j in range(2)] for i in range(2)]
  A=[[add(mul(const(r*r),P[i][j]),mul(const(s*s),QP[i][j])) for j in range(2)] for i in range(2)]
  check(mm(B,B)==A)
  check(mstar(B)==B)
  check(mm(P,QP)==[[{},{}],[{},{}]])
print(f"ANI3-49: {checks} exact assertions PASS")
