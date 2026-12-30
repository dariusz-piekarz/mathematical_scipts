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
print(n)
