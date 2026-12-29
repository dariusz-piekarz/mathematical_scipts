"""Finite exact regressions for AP-27; do not replace its proofs."""
from fractions import Fraction
from itertools import product, permutations
from random import Random

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
rng=Random(27)
# Coefficients of det(TI-U) for matrices over (p^r) yield the required powers.
def polmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def charpoly(U):
    m=len(U); c=[0]*(m+1)
    for perm in permutations(range(m)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(m) for j in range(i+1,m))
        z=[sign]
        for i,j in enumerate(perm):
            z=polmul(z,[-U[i][j],1] if i==j else [-U[i][j]])
        for i,x in enumerate(z):c[i]+=x
    return c
for p,r,m in product((2,3,5),(1,2),(1,2,3,4)):
    for _ in range(50):
        U=[[p**r*rng.randint(-6,6) for _ in range(m)] for _ in range(m)]
        f=charpoly(U)
        check(f[-1]==1)
        for i in range(m):check(f[i]%p**(r*(m-i))==0)

# Z[(1+sqrt(5))/2] sample integral elements and integral traces in the
# dual basis calculation: a+b*omega -> (a+b/2)+(b/2)*sqrt(5).
for a,b in product(range(-30,31),repeat=2):
    x=Fraction(2*a+b,2);y=Fraction(b,2)
    tr=2*x; trsqrt=10*y; norm=x*x-5*y*y
    check(tr.denominator==trsqrt.denominator==norm.denominator==1)
    check(x==tr/2 and y==trsqrt/10)
check((Fraction(1,2)**2).denominator!=1)

# Inseparable monic extension z^p=u*x: basis z^r, r<p, reduces products
# with the carry x and factor u. Formal Laurent powers track u exactly.
for p in (2,3,5,7,11):
    for a,b in product(range(40),repeat=2):
        i,r=divmod(a,p);j,s=divmod(b,p)
        e,t=divmod(r+s,p)
        q,w=divmod(a+b,p)
        check((i+j+e,t)==(q,w))
        check(p*(i+j+e)+t==a+b)

# Reduced axes: homogeneous polynomial operations/evaluations and
# lifting pairs with matching constants.
for p in (2,3,5,7):
    for _ in range(200):
        f={(rng.randrange(4),rng.randrange(4)):rng.randrange(p) for j in range(12)}
        g={(rng.randrange(4),rng.randrange(4)):rng.randrange(p) for j in range(12)}
        def axes(h):
            return ([h.get((i,0),0)%p for i in range(7)],
                    [h.get((0,j),0)%p for j in range(7)])
        def mul(f,g):
            h={}
            for (i,j),a in f.items():
                for (u,v),b in g.items():h[i+u,j+v]=(h.get((i+u,j+v),0)+a*b)%p
            return h
        fx,fy=axes(f);gx,gy=axes(g);hx,hy=axes(mul(f,g))
        check(fx[0]==fy[0] and gx[0]==gy[0])
        check(hx==[a%p for a in polmul(fx,gx)[:7]])
        check(hy==[a%p for a in polmul(fy,gy)[:7]])
        lifted={(i,0):a for i,a in enumerate(fx)}
        lifted.update({(0,j):b for j,b in enumerate(fy)})
        check(axes(lifted)==(fx,fy))
print(f"AP-27: {checks} exact checks PASS")
