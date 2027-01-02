from itertools import product
S=set(range(4)); T=set(range(3)); subsets=lambda S:[{a for j,a in enumerate(sorted(S)) if n>>j&1} for n in range(1<<len(S))]
n=0
for A,B in product(subsets(S),repeat=2):
 for x in S:
  assert (x in A and x in B)==(x in A&B); assert (x not in A)==(x in S-A); n+=2
  if x in A-B: assert not A<=B; n+=1
for C in subsets(S.__class__(product(S,T))):
 for A in subsets(S):
  image={y for x,y in C if x in A}; assert image=={y for x,y in C & set(product(A,T))}; n+=1
for i in range(12):
 for A in subsets(set(range(i+1))):
  if 0 not in A: continue
  m=max(j for j in range(i+1) if set(range(j+1))<=A)
  assert m in A
  for j in range(i+1):
   if set(range(j+1))<=A: assert m>=j; n+=1
print(n)
