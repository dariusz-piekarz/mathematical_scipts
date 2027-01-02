"""Exact rational checks for spline bases and stability identities."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations
n=0
def check(b):
    global n
    assert b
    n+=1
def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for j,x in enumerate(a):c[j]+=x
    for j,x in enumerate(b):c[j]+=x
    return c
def scale(a,u):return [u*x for x in a]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def ev(a,x,r=0):
    return sum(a[i]*F(factorial(i),factorial(i-r))*x**(i-r) for i in range(r,len(a)))
def pad(a,p):return (a+[F(0)]*(p+1))[:p+1]
def elem(t,k):
    return sum(prod(q) for q in combinations(t,k))
def prod(t):
    x=F(1)
    for v in t:x*=v
    return x
for p in range(6):
    for mult in [1,max(1,p),p+1]:
        t=[F(0)]*(p+1)+[F(1,7)]*mult+[F(4,5)]*max(1,p+1-mult)+[F(1)]*(p+1)
        nbas=len(t)-p-1
        pieces=[]
        for l in range(len(t)-1):
            if t[l]==t[l+1]:continue
            base=[[F(i==l)] for i in range(len(t)-1)]
            for k in range(1,p+1):
                prev=base;base=[]
                for i in range(len(prev)-1):
                    d=t[i+k]-t[i]; e=t[i+k+1]-t[i+1]
                    A=mul(prev[i],[-t[i]/d,1/d]) if d else [F(0)]
                    B=mul(prev[i+1],[t[i+k+1]/e,-1/e]) if e else [F(0)]
                    base.append(add(A,B))
                for i,P in enumerate(base):
                    if i<l-k or i>l:check(not any(P))
                    d=t[i+k]-t[i];e=t[i+k+1]-t[i+1]
                    der=add(scale(prev[i],k/d) if d else [F(0)],scale(prev[i+1],-k/e) if e else [F(0)])
                    check(pad(der,k-1)==pad([j*P[j] for j in range(1,len(P))],k-1))
            pieces.append((l,base))
            for q in range(1,10):
                x=t[l]+F(q,10)*(t[l+1]-t[l])
                vals=[ev(P,x) for P in base]
                check(sum(vals)==1 and min(vals)>=0)
                check(all(vals[i]>0 for i in range(l-p,l+1)))
                for y in [F(-1),F(2,7),F(2),F(3)]:
                    check(sum(vals[i]*prod(y-t[i+j] for j in range(1,p+1)) for i in range(nbas))==(y-x)**p)
            # Exact local dual functional, independent of knot spacings.
            for i in range(l-p,l+1):
                z=t[i+1:i+p+1]
                for j in range(l-p,l+1):
                    check(sum(v*elem(z,k)/comb(p,k) for k,v in enumerate(base[j]))==int(i==j))
        for (l,A),(k,B) in zip(pieces,pieces[1:]):
            x=t[l+1];m=t.count(x)
            for i in range(nbas):
                for r in range(p-m+1):check(ev(A[i],x,r)==ev(B[i],x,r))
print(f"TA-16: {n} exact assertions PASS")
