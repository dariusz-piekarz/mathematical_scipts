from itertools import product
S=[s for n in range(5) for s in product((-1,1),repeat=n)]
def key(s):return s+(0,)*(5-len(s))
def lt(a,b):return key(a)<key(b)
n=0
for x,y,z in product(S,repeat=3):
 if lt(x,y) and lt(y,z): assert lt(x,z); n+=1
for l,r in product(S,repeat=2):
 if not lt(l,r):continue
 p=()
 while not (lt(l,p) and lt(p,r)):
  p += (1,) if not lt(l,p) else (-1,)
 assert len(p)<=5
 for x in S:
  if lt(l,x) and lt(x,r):assert x[:len(p)]==p; n+=1
for x in S:
 L=[x[:j] for j in range(len(x)) if lt(x[:j],x)]; R=[x[:j] for j in range(len(x)) if lt(x,x[:j])]
 for y in S:
  if all(lt(l,y) for l in L) and all(lt(y,r) for r in R): assert y[:len(x)]==x; n+=1
# Finite sign sequences are dyadic surreal numbers; independently
# evaluate their real dyadic values and test recursion for addition.
from functools import lru_cache
from fractions import Fraction
def cmp(a,b):
 length=max(len(a),len(b))
 a=a+(0,)*(length-len(a)); b=b+(0,)*(length-len(b))
 return (a>b)-(a<b)
def opts(x):
 return ([x[:j] for j in range(len(x)) if cmp(x[:j],x)<0],
         [x[:j] for j in range(len(x)) if cmp(x[:j],x)>0])
def cut(L,R):
 assert all(cmp(l,r)<0 for l in L for r in R)
 p=()
 while True:
  if any(cmp(l,p)>=0 for l in L): p+=(1,)
  elif any(cmp(r,p)<=0 for r in R): p+=(-1,)
  else:return p
  assert len(p)<=max([len(t) for t in L+R]+[0])+1
@lru_cache(None)
def add(a,b):
 al,ar=opts(a);bl,br=opts(b)
 return cut([add(t,b) for t in al]+[add(a,t) for t in bl],
            [add(t,b) for t in ar]+[add(a,t) for t in br])
def neg(x): return tuple(-t for t in x)
@lru_cache(None)
def value(x):
 if not x:return Fraction(0)
 L,R=opts(x)
 if not L:return min(value(t) for t in R)-1
 if not R:return max(value(t) for t in L)+1
 return (max(value(t) for t in L)+min(value(t) for t in R))/2
for x,y in product(S,repeat=2):
 assert value(add(x,y))==value(x)+value(y);n+=1
 assert add(x,y)==add(y,x);n+=1
 assert add(x,neg(x))==();n+=1
for x,y,z in product(S,repeat=3):
 assert add(add(x,y),z)==add(x,add(y,z));n+=1
 if cmp(x,y)<0:assert cmp(add(x,z),add(y,z))<0;n+=1
print(n)
