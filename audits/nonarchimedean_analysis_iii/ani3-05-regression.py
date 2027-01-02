"""Finite exact norm, matrix, perturbation and iteration checks."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(cond):
    global count
    assert cond
    count+=1

def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)

def norm(x,w):
    return max(wi*a3(t) for wi,t in zip(w,x))

def mv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)

def matnorm(A,w,v):
    return max(v[i]*a3(A[i][j])/w[j] for i in range(len(v)) for j in range(len(w)))

w=(Q(1,2),Q(2));v=(Q(3),Q(5,2))
vals=(Q(0),Q(1),Q(3),Q(1,3),Q(-1))
for coeffs in product(vals, repeat=4):
    A=(coeffs[:2],coeffs[2:])
    N=matnorm(A,w,v)
    for x in product(vals,repeat=2):
        check(norm(mv(A,x),v)<=N*norm(x,w))
    check(max(norm(mv(A,e),v)/norm(e,w) for e in ((1,0),(0,1)))==N)
# Scalar Neumann series and perturbation identities over Q with 3-adic norm.
for a,t in product((Q(0),Q(3),Q(6),Q(9),Q(3,2),Q(27,4)),(Q(1),Q(3),Q(1,3),Q(-2))):
    q=a3(a);check(q<1)
    b=1/(1-a)
    check(a3(b)==1)
    check(a3(b-1)==q)
    for n in range(12):
        partial=sum(a**j for j in range(n+1))
        check((1-a)*partial==1-a**(n+1))
        check(a3(b-partial)<=q**(n+1))
    S=t*(1-a)
    check(a3(S)==a3(t))
    check(a3(1/S)==a3(1/t))
    check(a3(1/S-1/t)==a3(1/t)**2*a3(S-t))
    # For affine x-> ax+c, exact a posteriori estimate via isometry.
    for c,x0 in product(vals,repeat=2):
        star=c/(1-a)
        x=x0
        for n in range(8):
            xnext=a*x+c
            check(a3(x-star)==a3(xnext-x))
            check(a3(x-star)<=q**n*a3(x0-star))
            x=xnext
# The unit ball supremum need not realize the norm ratio.
for w in (Q(4,3),Q(3,2),Q(5,2),Q(299,100)):
    ratio=1/w
    unitvals=[Q(3)**j for j in range(-10,11) if w*Q(3)**j<=1]
    M=max(unitvals)
    check(M==Q(1,3))
    check(M<ratio<=3*M)
# Exact remainder norm in noncommutative two-dimensional endomorphism algebra.
unit=((Q(1),Q(0)),(Q(0),Q(1)))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def ma(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def mn(A):return max(a3(a) for row in A for a in row)
for co in product((Q(0),Q(3),Q(6),Q(9)),repeat=4):
    A=(co[:2],co[2:]); B=sub(unit,A)
    d=B[0][0]*B[1][1]-B[0][1]*B[1][0]
    inv=((B[1][1]/d,-B[0][1]/d),(-B[1][0]/d,B[0][0]/d))
    check(mn(inv)==mn(B)==1)
    p=unit; S=unit
    for _ in range(7):
        p=mm(p,A)
        check(mn(sub(inv,S))==mn(p))
        check(sub(inv,S)==mm(p,inv))
        S=ma(S,p)
print(f"ANI3-05: {count} exact assertions PASS")
