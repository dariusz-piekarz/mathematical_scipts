"""Finite models for projective systems, quotient seminorms and difference operators."""
from fractions import Fraction as Q
from itertools import product

count=0
def check(c):
    global count
    assert c
    count+=1
def a3(x):
    x=Q(x)
    if not x:return Q(0)
    n,d=abs(x.numerator),x.denominator;e=0
    while n%3==0:n//=3;e+=1
    while d%3==0:d//=3;e-=1
    return Q(3)**(-e)
def pn(x,n):return max(map(a3,x[:n]),default=Q(0))
def d(x,y):return max(Q(1,2**n)*min(Q(1),pn(tuple(a-b for a,b in zip(x,y)),n)) for n in range(1,len(x)+1))
V=[Q(-3),Q(-1),Q(0),Q(1,3),Q(1),Q(3)]
xs=list(product(V,repeat=2))
# Translation-invariant ultrametric derived from increasing seminorms.
for x,y,z in product(xs,repeat=3):
    check(d(x,z)<=max(d(x,y),d(y,z)))
    check(d(tuple(a+c for a,c in zip(x,z)),tuple(b+c for b,c in zip(y,z)))==d(x,y))
# Exact equations in finite prefixes with contractive transition scalars.
for t in product((Q(0),Q(1),Q(3),Q(-1)),repeat=3):
    for y in product(V,repeat=3):
        b=[None]*4;b[3]=Q(1,3)
        for i in reversed(range(3)):b[i]=y[i]+t[i]*b[i+1]
        check(tuple(b[i]-t[i]*b[i+1] for i in range(3))==y)
        # Replacing terminal coordinate induces backward controlled perturbation.
        c=[None]*4;c[3]=b[3]+Q(9)
        for i in reversed(range(3)):c[i]=y[i]+t[i]*c[i+1]
        check(all(a3(c[i]-b[i])<=a3(c[i+1]-b[i+1]) for i in range(3)))
# Coordinate quotient by a subspace: norms in finite truncations.
for x in product(V,repeat=3):
    for n in range(1,4):
        h=(x[0],Q(0),Q(0))
        q=pn(tuple(a-b for a,b in zip(x,h)),n)
        check(q==max([a3(x[i]) for i in range(1,n)]+[Q(0)]))
        for a in V:
            check(pn((x[0]-a,x[1],x[2]),n)>=q)
# Weighted rapid sequence exact ratios and inclusion bounds.
for x in product(V,repeat=4):
    p=lambda n:max(Q(3)**(n*k)*a3(a) for k,a in enumerate(x))
    for n in range(1,5):check(p(n)<=p(n+1))
for k,n in product(range(20),range(1,6)):
    check(Q(3)**((n+1)*k)/Q(3)**(n*k)==Q(3)**k)
    check(Q(3)**(n*k)*a3(Q(3)**((n+1)*k))==Q(3)**(-k))
# In the tail inclusion example, a finite triangular system forces x_1=(1,...,1).
for n in range(1,31):
    xs=[[Q(0)]*n for _ in range(n+1)]
    for i in reversed(range(n)):
        xs[i]=xs[i+1][:]
        xs[i][i]+=1
    check(xs[0]==[1]*n)
    for i in range(n):
        check(xs[i][:i]==[0]*i)
        check([a-b for a,b in zip(xs[i],xs[i+1])]==[int(j==i) for j in range(n)])
# Stable image and pro-zero quotient: identity on first coordinate,
# with a zero transition every three levels on the second coordinate.
for yy in product(V,repeat=4):
    u=(Q(1),Q(1),Q(0),Q(1))
    b=[sum((Q(1) if k==i else __import__('math').prod(u[i:k]))*yy[k] for k in range(i,4)) for i in range(4)]+[Q(0)]
    check(all(b[i]-u[i]*b[i+1]==yy[i] for i in range(4)))
    a=[Q(0)]
    for y in yy:a.append(a[-1]-y)
    check(all(a[i]-a[i+1]==yy[i] for i in range(4)))
print(f"ANI3-19: {count} exact assertions PASS")
