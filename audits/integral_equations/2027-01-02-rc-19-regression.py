"""Finite exact Laurent coefficient tests for scalar Riemann--Hilbert factorization."""
from random import Random
from fractions import Fraction as Q
n=0
def check(c):
 global n
 assert c
 n+=1
def add(a,b):
 return {i:a.get(i,0)+b.get(i,0) for i in set(a)|set(b)}
def neg(a):return {i:-v for i,v in a.items()}
def shift(a,k):return {i+k:v for i,v in a.items()}
def clean(a):return {i:v for i,v in a.items() if v}
r=Random(19)
for k in range(-6,7):
 for _ in range(500):
  q={i:Q(r.randint(-6,6),3) for i in range(-10,11)}
  qp={i:v for i,v in q.items() if i>=0}; qm={i:v for i,v in q.items() if i<0}
  p={i:Q(r.randint(-6,6),3) for i in range(max(k,0))}
  A=add(qp,p);B=shift(add(p,neg(qm)),-k)
  check(clean(add(A,neg(shift(B,k))))==clean(q))
  check(all(i>=0 for i in clean(A)))
  ok=all(i<0 for i in clean(B))
  expected=k>=0 or all(q[j]==0 for j in range(k,0))
  check(ok==expected)
  if k<0:
   for j in range(k,0):q[j]=0
   A={i:v for i,v in q.items() if i>=0}
   B=shift(neg({i:v for i,v in q.items() if i<0}),-k)
   check(all(i<0 for i in clean(B)))
   check(clean(add(A,neg(shift(B,k))))==clean(q))
print(f'RC-19: {n} exact checks PASS')
