"""Finite exact verification of confluent interpolation and multivariate grids."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import product
n=0
def check(b):
    global n
    assert b
    n+=1
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def ev(a,x,r=0):
    return sum(a[i]*F(factorial(i),factorial(i-r))*x**(i-r) for i in range(r,len(a)))
for z in [([F(0),F(1),F(0),F(2),F(1),F(2)]),([F(-1),F(0),F(-1),F(-1),F(1)]),([F(0)]*6)]:
    for s in range(1,12):
        f=[F((-1)**i*(s+i),i+1) for i in range(len(z))]
        H=[F(0)]*len(z); W=[F(1)]; count={}
        for x in z:
            r=count.get(x,0)
            d=(ev(f,x,r)-ev(H,x,r))/ev(W,x,r)
            for k,v in enumerate(W):H[k]+=d*v
            count[x]=r+1
            for y,m in count.items():
                for a in range(m):check(ev(H,y,a)==ev(f,y,a))
            W=mul(W,[-x,F(1)])
        check(H==f)
# Confluent cardinal functions at rational nodes, data and partition of unity.
for m in range(2,7):
    z=[F(i,m-1) for i in range(m)]
    L=[]
    for i,x in enumerate(z):
        a=[F(1)]
        for j,y in enumerate(z):
            if j!=i:a=mul(a,[-y/(x-y),1/(x-y)])
        q=mul(a,a)
        H=mul(q,[1+2*ev(a,x,1)*x,-2*ev(a,x,1)])
        G=mul(q,[-x,F(1)])
        L.append(H)
        for j,y in enumerate(z):
            check(ev(H,y)==(i==j) and ev(H,y,1)==0)
            check(ev(G,y)==0 and ev(G,y,1)==(i==j))
    for k in range(81):check(sum(ev(a,F(k,80)) for a in L)==1)
# Simplex interpolation: exact triangular evaluation.
for d in range(1,5):
    for m in range(1,5):
        S=sorted([a for a in product(range(m+1),repeat=d) if sum(a)<=m],key=lambda a:(sum(a),a))
        check(len(S)==comb(m+d,d))
        for i,b in enumerate(S):
            for j,a in enumerate(S):
                v=1
                for x,y in zip(b,a):v*=comb(x,y) if x>=y else 0
                if j>i:check(v==0)
                if i==j:check(v==1)
# Explicit overshoot and clustered instability
H=[F(0),F(4),F(-9),F(6)]
check(ev(H,F(0))==0 and ev(H,F(1))==1)
check(ev(H,F(0),1)==4 and ev(H,F(1),1)==4 and ev(H,F(1,2),1)==F(-1,2))
for k in range(3,30):
    eps=F(1,k); P=[F(0),F(0),3/eps**2,-2/eps**3]
    check(ev(P,eps)==1 and ev(P,eps,1)==0)
    check(abs(ev(P,F(1)))>=k*k)
# Integrated monotone input used for the illustration.
f=[F(0),F(4),-F(77,5),F(158,5),F(-32),F(64,5)]
check(ev(f,F(0))==0 and ev(f,F(1))==1)
check(ev(f,F(0),1)==ev(f,F(1),1)==4)
check(ev(H,F(1,3))==F(5,9) and ev(H,F(2,3))==F(4,9))
for i in range(121):
    x=F(i,120)
    check(ev(f,x,1)==4*(1-2*x)**4+F(6,5)*x*(1-x))
    check(ev(H,x,1)==18*(x-F(1,3))*(x-F(2,3)))
print(f"TA-14: {n} exact assertions PASS")
