from math import factorial
n=0
for top in range(1,13):
 S=set(range(top+1))
 for b in range(1<<(top+1)):
  A={j for j in S if b>>j&1}; D=S-A
  if A:
   assert min(A) in A and max(A) in A; n+=2
  if 0 in A and D:
   m=min(D); assert set(range(m))<=A and m not in A; n+=1
  if D:
   q=max(D); assert all(k in A for k in range(q+1,top+1)); n+=1
  if A and all(k in A for a in A for k in range(a+1)):
   assert A==set(range(max(A)+1)); n+=1
  if A and all(k in A for a in A for k in range(a,top+1)):
   assert A==set(range(min(A),top+1)); n+=1
for i in range(1,31):
 for k in range(1,i+1): assert factorial(i)%k==0; n+=1
print(n)
