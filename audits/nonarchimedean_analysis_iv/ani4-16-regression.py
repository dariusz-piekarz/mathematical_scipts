"""Finite models: truncated jets, cusp normalization, fibers and inseparability."""
from itertools import product
from random import Random
r=Random(16); n=0
def check(x):
    global n
    assert x
    n+=1
def mul(a,b,p,k):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1))%p for j in range(k))
def add(a,b,p): return tuple((x+y)%p for x,y in zip(a,b))
for p in (2,3,5,7,11):
    for k in range(2,9):
        for _ in range(150):
            h=(r.randrange(1,p),)+tuple(r.randrange(p) for _ in range(k-1))
            inv=[pow(h[0],-1,p)]
            for j in range(1,k):
                inv.append(-sum(h[i]*inv[j-i] for i in range(1,j+1))*inv[0]%p)
            check(mul(h,inv,p,k)==(1,)+(0,)*(k-1))
            a=tuple(r.randrange(p) for _ in range(k))
            check(mul(mul(a,h,p,k),inv,p,k)==a)
            # Algebra of cusp modulo a truncation in t; exact image excludes t.
            b=tuple(r.randrange(p) for _ in range(k))
            g=tuple(a[2*i] for i in range((k+1)//2))
            j=tuple(a[i] for i in range(3,k,2))
            rep=[0]*k
            for i,c in enumerate(g): rep[2*i]=c
            for i,c in enumerate(j): rep[2*i+3]=c
            check(all(rep[i]==a[i] for i in range(k) if i!=1))
            check(rep[1]==0)
            rep[1]=a[1]
            check(tuple(rep)==a)
            a2=list(a);b2=list(b);a2[1]=0;b2[1]=0
            check(mul(a2,b2,p,k)[1]==0)
# Example inseparable base change: (u+e)^p=u^p in characteristic p with e^p=0.
for p in (2,3,5,7):
    for u in range(p):
        for v in range(p):
            x=(u,v)+(0,)*(p-2);a=(1,)+(0,)*(p-1)
            for _ in range(p): a=mul(a,x,p,p)
            check(a==(pow(u,p,p),)+(0,)*(p-1))
# finite split fiber K[T]/((T-a)(T-b)): evaluation is ring isomorphism to K^2
for p in (2,3,5,7):
    for a,b in product(range(p),repeat=2):
        if a==b: continue
        ev=lambda coeff:tuple((coeff[0]+coeff[1]*x)%p for x in (a,b))
        check(len({ev(c) for c in product(range(p),repeat=2)})==p*p)
        for _ in range(20):
            c=[r.randrange(p) for _ in range(2)];d=[r.randrange(p) for _ in range(2)]
            # T^2 = (a+b)T - ab
            out=((c[0]*d[0]-a*b*c[1]*d[1])%p,
                 (c[0]*d[1]+c[1]*d[0]+(a+b)*c[1]*d[1])%p)
            check(ev(out)==tuple(x*y%p for x,y in zip(ev(c),ev(d))))
# Successive monic division in independent variables gives commuting remainders.
import sympy as sp
x,y=sp.symbols('x y')
def rem_axis(a,f,axis,p):
    a=dict(a);d=len(f)-1
    while any(k[axis]>=d and v%p for k,v in a.items()):
        k=max((k for k,v in a.items() if k[axis]>=d and v%p),key=lambda k:k[axis])
        v=a.pop(k)%p
        for j,c in enumerate(f[:-1]):
            z=list(k);z[axis]=z[axis]-d+j;z=tuple(z)
            a[z]=(a.get(z,0)-v*c)%p
    return {k:v%p for k,v in a.items() if v%p}
for p in (2,3,5,7):
    for _ in range(60):
        k=r.randrange(1,4)
        f=sp.Poly((x**2+r.randrange(p)*x+r.randrange(p))**k,x,modulus=p)
        g=sp.Poly((y**2+r.randrange(p)*y+r.randrange(p))**k,y,modulus=p)
        fc=list(map(int,reversed(f.all_coeffs())));gc=list(map(int,reversed(g.all_coeffs())))
        a={(i,j):r.randrange(p) for i,j in product(range(8),repeat=2)}
        h=rem_axis(rem_axis(a,fc,0,p),gc,1,p)
        j=rem_axis(rem_axis(a,gc,1,p),fc,0,p)
        check(h==j)
        check(all(i<2*k and j<2*k for i,j in h))
        G=sp.groebner([f.as_expr(),g.as_expr()],x,y,modulus=p)
        ap=sp.Poly.from_dict(a,(x,y),modulus=p).as_expr()
        hp=sp.Poly.from_dict(h,(x,y),modulus=p).as_expr()
        check(G.reduce(ap-hp)[1]==0)
print(f"{n} exact finite assertions PASS")
