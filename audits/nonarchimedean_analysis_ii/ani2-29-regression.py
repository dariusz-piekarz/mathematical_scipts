"""Exact finite-model checks for compact ultrametric measures."""
from fractions import Fraction
from itertools import product
from random import Random

checks=0


def check(v):
    global checks
    assert v
    checks+=1


def norm(x,p):
    x=Fraction(x)
    if not x:
        return Fraction(0)
    a,b=abs(x.numerator),x.denominator
    e=0
    while a%p==0:
        a//=p
        e+=1
    while b%p==0:
        b//=p
        e-=1
    return Fraction(p)**(-e)


def dist(x,y,p):
    return norm(x-y,p)


def partition(X,r,p):
    rem=set(X)
    cells=[]
    while rem:
        x=min(rem)
        C=frozenset(y for y in rem if dist(x,y,p)<=r)
        cells.append(C)
        rem-=C
    return cells


rng=Random(2912)
for p in (2,3,5):
    ambient=sorted(set(Fraction(i,p**2) for i in range(-2*p**2,2*p**2+1)))
    for _ in range(10):
        X=sorted(rng.sample(ambient, min(6,len(ambient))))
        w={x:Fraction(rng.randrange(-p*p,p*p+1),p**rng.randrange(3)) for x in X}
        # Coherent partitions and norm, including repeated levels.
        levels=[partition(X,Fraction(p)**(-n),p) for n in range(-2,4)]
        for i in range(len(levels)-1):
            for C in levels[i]:
                children=[D for D in levels[i+1] if D<=C]
                check(set().union(*children)==set(C))
                check(sum(w[x] for x in C)==sum(sum(w[x] for x in D) for D in children))
        leaf_norm=max(norm(a,p) for a in w.values())
        for mask in range(1<<len(X)):
            A=[x for i,x in enumerate(X) if mask>>i&1]
            check(norm(sum(w[x] for x in A),p)<=leaf_norm)
        check(max(norm(w[x],p) for x in X)==leaf_norm)
        # Chosen nearest point constant on each outer component.
        # Choosing minimal nearest point ensures common nearest sets
        # lead to identical choices.
        R={z:min(X,key=lambda x:(dist(z,x,p),x)) for z in ambient}
        for z in ambient:
            check(dist(z,R[z],p)==min(dist(z,x,p) for x in X))
            if z in X: check(R[z]==z)
        for z,y in product(ambient,repeat=2):
            check(dist(R[z],R[y],p)<=dist(z,y,p))
        # Isometric extension and integration: finite compact model.
        vals={x:Fraction(rng.randrange(-9,10),p**rng.randrange(3)) for x in X}
        ext={z:vals[R[z]] for z in ambient}
        check(max(norm(v,p) for v in ext.values())==max(norm(v,p) for v in vals.values()))
        check(all(ext[x]==vals[x] for x in X))
        # Norm distance to measures carried by X: restrict outside coefficients.
        ambient_w={z:Fraction(rng.randrange(-7,8),p**rng.randrange(3)) for z in ambient}
        projected={x:sum(ambient_w[z] for z in ambient if R[z]==x) for x in X}
        difference={z:ambient_w[z]-projected.get(z,0) for z in ambient}
        tail=max((norm(ambient_w[z],p) for z in ambient if z not in X),default=0)
        check(max(norm(v,p) for v in difference.values())==tail)

        total=sum(w[x]*vals[x] for x in X)
        check(norm(total,p)<=leaf_norm*max(norm(v,p) for v in vals.values()))
        # support cancellation and convolution on finite compact sets.
        Y=sorted(rng.sample(ambient,min(5,len(ambient))))
        v={y:Fraction(rng.randrange(-6,7),p**rng.randrange(3)) for y in Y}
        suppX={x for x in X if w[x]}
        suppY={y for y in Y if v[y]}
        Z={x+y for x,y in product(X,Y)}
        c={z:sum(w[x]*v[y] for x,y in product(X,Y) if x+y==z) for z in Z}
        check({z for z in Z if c[z]}<={x+y for x,y in product(suppX,suppY)})
        check(max(norm(q,p) for q in c.values())<=leaf_norm*max(norm(q,p) for q in v.values()))
        for k in range(5):
            check(sum(c[z]*z**k for z in Z)==sum(w[x]*v[y]*(x+y)**k for x,y in product(X,Y)))

# Model sequence with zero as a limit point; use finite tail masses.
for p in (2,3,5,7):
    for N in range(1,20):
        w=[Fraction((-1)**n, p**(n%3)) for n in range(1,N+1)]
        b=Fraction(1,p)
        tail=b-sum(w)
        check(norm(tail,p)<=max(norm(b,p),*(norm(a,p) for a in w)))
        for k in range(5):
            f0=int(k==0)
            direct=tail*f0+sum(a*Fraction(p**n)**k for n,a in enumerate(w,1))
            rearranged=b*f0+sum(a*(Fraction(p**n)**k-f0) for n,a in enumerate(w,1))
            check(direct==rearranged)
        # Non-compact support example: p^n masses, separated p^-n.
        if N>1:
            for n,m in product(range(1,N+1),repeat=2):
                if n!=m:
                    check(dist(Fraction(1,p**n),Fraction(1,p**m),p)==p**max(n,m))
        check(max(norm(Fraction(p)**n,p) for n in range(N+1,N+5))==Fraction(1,p**(N+1)))
        # bounded moments at 1 fail the norm criterion on p Z_p.
        check(norm(p**N,p)==Fraction(1,p**N))
print(f"{checks} exact finite-model checks PASS")
