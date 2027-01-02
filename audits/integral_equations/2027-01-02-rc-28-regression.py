"""Finite exact Calderon block consistency and energy checks."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
# Scalar compatible Calderon blocks with V>0, W=(1/4-k^2)/V.
def mm(A,B):
 return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def add(A,B):return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
I=[[1,0],[0,1]];Z=[[0,0],[0,0]]
for k,v in product((Q(i,20) for i in range(-10,11)),(Q(i,7) for i in range(1,21))):
 w=(Q(1,4)-k*k)/v
 C=[[Q(1,2)-k,v],[w,Q(1,2)+k]]
 D=[[Q(1,2)+k,-v],[-w,Q(1,2)-k]]
 check(mm(C,C)==C and mm(D,D)==D)
 check(add(C,D)==I and mm(C,D)==Z and mm(D,C)==Z)
 check(k*k+v*w==Q(1,4) and v>0 and w>=0)
# Energy algebra of trace jumps; pairing identity independent of average.
for gm,gp,q in product(range(-7,8),repeat=3):
 psi=gp-gm; Wpsi=-q
 check(q*gm-q*gp==Wpsi*psi)
# Mixed Green identities in a two-component model with K'=K transpose.
def mv(A,u):return [sum(a*b for a,b in zip(row,u)) for row in A]
def dot(v,w):return sum(a*b for a,b in zip(v,w))
def plus(v,w,scale):return [a+scale*b for a,b in zip(v,w)]
for a,b,c,d in product(range(-2,3),repeat=4):
 K=[[a,b],[c,d]];Kp=[[a,c],[b,d]]
 for phi,psi in (((1,2),(-2,1)),((0,3),(2,0)),((-1,0),(1,3))):
  km=mv(K,psi);kp=mv(Kp,phi)
  left=dot(plus(kp,phi,Q(1,2)),plus(km,psi,-Q(1,2)))
  right=dot(plus(kp,phi,-Q(1,2)),plus(km,psi,Q(1,2)))
  check(left==right and dot(phi,km)==dot(kp,psi))
print(f'RC-28: {n} exact checks PASS')

