"""Finite exact regressions; Hahn convergence and support laws proved in ANI1-43."""
from fractions import Fraction as Q
from itertools import product
from math import factorial,comb
from random import Random
n=0
def check(ok):
 global n
 assert ok
 n+=1
# Rank-two ordered value group and multiplication weights.
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(k,a):return tuple(k*x for x in a)
for a,b,c,d in product(range(-3,4),repeat=4):
 x=(a,b);y=(c,d)
 for k in range(1,6):
  check((x<y)==(plus(x,(k,-k))<plus(y,(k,-k))))
  check((x<y)==(sc(k,x)<sc(k,y)))
# Concrete cofinal/noncofinal examples; testing finite thresholds only.
for j in range(1,201):
 check(sc(j,(0,2))<(1,0))
 for a,b in product(range(-3,4),repeat=2):
  check(sc(j+abs(a)+1,(1,0))>(a,b))
# Formal coefficient recursion and support in finite monoids.
N=12
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,c):return [c*x for x in a]
def mul(a,b):return [sum((a[k]*b[j-k] for k in range(j+1)),Q(0)) for j in range(N)]
def J(a):return [Q(0)]+[a[k]/Q(k+1) for k in range(N-1)]
X=[Q(0),Q(1)]+[Q(0)]*(N-2)
def const(c):return [Q(c)]+[Q(0)]*(N-1)
rng=Random(143)
for _ in range(220):
 a,b,c,d=(Q(rng.randint(-3,3)) for j in range(4))
 f=lambda y:add(add(const(a),scale(X,b)),add(scale(y,c),scale(mul(y,y),d)))
 y=const(0)
 for k in range(N-1):
  y[k+1]=f(y)[k]/Q(k+1)
 check(y==J(f(y)))
 for k in range(N-1):check((k+1)*y[k+1]==f(y)[k])
 y2=const(0)
 for k in range(N):y2=J(f(y2))
 check(y==y2)
# Formal exp coefficients and Laurent valuation scaling.
for p,q in product(range(-4,5),repeat=2):
 a=(p,q);delta=max((0,0),(-p,-q))
 for j in range(1,30):
  check(plus(a,sc(j,delta))>=(0,0))
  for gamma in ((0,1),(1,0),(2,-3)):
   check(plus(sc(j,a),sc(j,gamma))==sc(j,plus(a,gamma)))
# Finite Hahn coefficient model with genuinely lexicographic positive exponents.
def haadd(a,b):
 c=a.copy()
 for e,v in b.items():c[e]=c.get(e,Q(0))+v
 return {e:v for e,v in c.items() if v}
def hamul(a,b):
 c={}
 for e,v in a.items():
  for f,w in b.items():
   g=plus(e,f);c[g]=c.get(g,Q(0))+v*w
 return {e:v for e,v in c.items() if v}
def hascale(a,z):return {e:v*z for e,v in a.items() if v*z}
for _ in range(90):
 # S={0,(0,1),(1,-2)}, explicit semigroup through degree 12.
 S=[(0,0),(0,1),(1,-2)]
 A=[{e:Q(rng.randint(-2,2)) for e in S} for k in range(3)]
 B=[{e:Q(rng.randint(-2,2)) for e in S} for k in range(3)]
 y=[{}]
 for j in range(10):
  rhs={e:v for e,v in (B[j] if j<len(B) else {}).items() if v}
  for k in range(min(j+1,len(A))):rhs=haadd(rhs,hamul(A[k],y[j-k]))
  y.append(hascale(rhs,Q(1,j+1)))
  for e in y[-1]:
   # e=m(1,-2)+n(0,1), m,n nonnegative.
   check(e[0]>=0 and e[1]+2*e[0]>=0)
  check(hascale(y[-1],j+1)==rhs)
# Characteristic p integration obstruction and kernel.
for p in (2,3,5,7,11,13):
 for _ in range(100):
  a=[rng.randrange(p) for j in range(30)]
  solvable=all(a[j]==0 for j in range(p-1,30,p))
  y=[rng.randrange(p)]+[0]*30
  for j in range(30):
   if (j+1)%p:y[j+1]=a[j]*pow(j+1,-1,p)%p
   else:y[j+1]=rng.randrange(p)
  check(([(j+1)*y[j+1]%p for j in range(30)]==a)==solvable)
  # Produce compatible right-hand side and solve with arbitrary kernel.
  a=[(j+1)*y[j+1]%p for j in range(30)]
  check(all(a[j]==0 for j in range(p-1,30,p)))
 for a in range(1,p):
  y=1
  for j in range(1,p):y=y*a*pow(j,-1,p)%p
  check(a*y%p!=0)
 check(comb(p,p)%p==1 and p%p==0)
# Exact weighted order changes under the partial primitive
# and under substitution X^p, in lexicographic Z^2.
for p in (2,3,5,7):
 for gamma in ((0,-2),(0,1),(1,-3)):
  for _ in range(60):
   weights={j:(rng.randrange(-3,4),rng.randrange(-3,4)) for j in range(15) if (j+1)%p and rng.randrange(2)}
   if weights:
    c=min(plus(v,sc(j,gamma)) for j,v in weights.items())
    check(min(plus(v,sc(j+1,gamma)) for j,v in weights.items())==plus(c,gamma))
    check(min(plus(v,sc(p*j,gamma)) for j,v in weights.items())==min(plus(v,sc(j,sc(p,gamma))) for j,v in weights.items()))
print(f'{n} exact assertions PASS')
