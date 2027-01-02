"""Finite models for scalar descent, multiplicative seminorms, and rectangular inverses."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
def a(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)
# Q(sqrt(2)) with 3-adic maximum norm on the unramified model.
def extmul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def en(x):return max(map(a,x))
vs=list(product((Q(-1),Q(0),Q(1),Q(3),Q(1,3)),repeat=2))
for x,y in product(vs,repeat=2):
    check(en(extmul(x,y))==en(x)*en(y))
    if x!=(0,0):
        N=x[0]**2-2*x[1]**2
        yinv=(x[0]/N,-x[1]/N)
        check(extmul(x,yinv)==(1,0) and en(yinv)*en(x)==1)
    check(a(x[0])<=en(x))
# F3 x F3, multiplicative {0,1}-valued seminorms are precisely the two projections' trivial values.
elts=list(product(range(3),repeat=2));idx={x:i for i,x in enumerate(elts)}
def pm(x,y):return tuple((a*b)%3 for a,b in zip(x,y))
def ps(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
found=[]
for bits in product((0,1),repeat=len(elts)):
    if bits[idx[(0,0)]]!=0 or bits[idx[(1,1)]]!=1:continue
    if all(bits[idx[pm(x,y)]]==bits[idx[x]]*bits[idx[y]]
           and bits[idx[ps(x,y)]]<=max(bits[idx[x]],bits[idx[y]])
           for x,y in product(elts,repeat=2)):
        found.append(bits)
check(set(found)=={tuple(int(x[j]!=0) for x in elts) for j in (0,1)})
for x in elts:
    check(max(p[idx[x]] for p in found)==int(x!=(0,0)))
    check(all(p[idx[x]]==1 for p in found)==all(y!=0 for y in x))
# Rectangular identity with finite models in dimension 3 versus 1.
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
def sub(A,B):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(A,B))
def add(A,B):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(A,B))
def scale(A,t):return tuple(tuple(x*t for x in r) for r in A)
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
I=eye(3)
for u,v in product(product((-1,0,1),repeat=3),repeat=2):
    X=tuple((Q(x),) for x in u);Y=(tuple(map(Q,v)),)
    m=1-mul(Y,X)[0][0]
    A=sub(I,mul(X,Y))
    if m:
        M=((1/m,),)
        B=add(I,mul(mul(X,M),Y))
        check(mul(A,B)==I and mul(B,A)==I)
    else:
        check(mul(A,X)==((0,),(0,),(0,)) and X!=((0,),(0,),(0,)))
# Exact weighted tensor norm in finite orthogonal rational-function models.
for t in (Q(0),Q(1),Q(3),Q(1,3)):
    if t==-1:continue
    for b,c in product(vs,repeat=2):
        f=t/(1+t);g=(1-t)/(1+t)
        z=tuple(f*x+g*y for x,y in zip(b,c))
        check(en(z)<=max(a(f)*en(b),a(g)*en(c)))
print(f'{count} exact assertions PASS')
