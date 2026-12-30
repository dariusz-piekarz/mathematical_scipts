from itertools import product
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def v(n,p):
 if not n:return float('inf')
 k=0
 while n%p==0:n//=p;k+=1
 return k
# Exact chains from first nonzero differing digit.
for p in (2,3,5,7):
 for digits in product(range(1,p),repeat=5):
  seq=[0]
  for i,d in enumerate(digits):seq.append(seq[-1]+d*p**i)
  for i in range(len(seq)):
   for j in range(i+1,len(seq)):
    check(v(seq[j]-seq[i],p)==i)
  for root in range(p**2):
   vals=[v(a-root,p) for a in seq]
   for i,z in enumerate(vals[:-1]):
    if z!=i:
     target=min(z,i)
     check(all(t==target for t in vals[i+1:]))
     break
 # finite residue-coordinate injection with different representative for each class
 N=4
 labels={}
 for x in range(p**N):
  signature=[]
  for i in range(N):
   mod=p**i
   rem=x%mod
   representative=rem+mod*((3*rem+i+1)%(p**(N-i)))
   signature.append(((x-representative)//mod)%p)
  signature=tuple(signature)
  check(signature not in labels);labels[signature]=x
# sqrt(7) approximations in Q3, exact root lift and polynomial valuation.
a=1
approximants=[(a,1)]
for n in range(1,40):
 j=next(j for j in range(3) if (a+j*3**n)**2%3**(n+1)==7%3**(n+1))
 a+=j*3**n
 check(v(a*a-7,3)>=n+1)
 approximants.append((a,n+1))
for i,(a,n) in enumerate(approximants):
 if i+1==len(approximants):break
 for b,m in approximants[i+1:]:
  check(v(a-b,3)>=n)
 # polynomial with constant valuation near root, since roots mod3 differ
 check(v(a+1,3)==0)
print(checks,'exact checks PASS')
