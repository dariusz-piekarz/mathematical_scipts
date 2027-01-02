"""Finite exact regressions for the graph conventions and annulus formula."""
from fractions import Fraction as Q
from random import Random
from itertools import product

rng = Random(4401)
checks = 0


def check(condition):
    global checks
    assert condition
    checks += 1


def lap(n, edges, values):
    out = [Q(0)]*n
    for u,v,w in edges:
        m = (values[v]-values[u])/w
        out[u] -= m
        out[v] += m
    return out


def solve(a, b):
    a = [list(row)+[val] for row,val in zip(a,b)]
    for i in range(len(a)):
        j = next(j for j in range(i,len(a)) if a[j][i])
        a[i],a[j] = a[j],a[i]
        p = a[i][i]
        a[i] = [v/p for v in a[i]]
        for j in range(len(a)):
            if j != i:
                p = a[j][i]
                a[j] = [x-p*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]


for n in range(2, 9):
    for _ in range(200):
        e = [(i,rng.randrange(i),Q(rng.randrange(1,12),rng.randrange(1,9)))
             for i in range(1,n)]
        e += [(rng.randrange(n),rng.randrange(n),Q(rng.randrange(1,12),rng.randrange(1,9)))
              for _ in range(rng.randrange(0,7))]
        f = [Q(rng.randrange(-20,21),rng.randrange(1,9)) for _ in range(n)]
        g = [Q(rng.randrange(-20,21),rng.randrange(1,9)) for _ in range(n)]
        d = lap(n,e,f)
        dg = lap(n,e,g)
        check(sum(d)==0)
        check(sum(x*y for x,y in zip(d,g)) == sum(
            (f[v]-f[u])*(g[v]-g[u])/w for u,v,w in e))
        check(sum(x*y for x,y in zip(d,g)) == sum(x*y for x,y in zip(dg,f)))
        check(sum(x*y for x,y in zip(d,f)) >= 0)
        # Dirichlet with two fixed vertices.
        b = [0,n-1]
        h = [Q(-3)] + [Q(0)]*(n-2) + [Q(5)]
        ints = list(range(1,n-1))
        cols = [lap(n,e,[Q(int(i==j)) for i in range(n)]) for j in ints]
        rows = [[c[i] for c in cols] for i in ints]
        rhs = [-lap(n,e,h)[i] for i in ints]
        for i,v in zip(ints,solve(rows,rhs)):
            h[i]=v
        for i in ints:
            check(lap(n,e,h)[i]==0)
            check(Q(-3)<=h[i]<=Q(5))
        # Poisson with fixed first vertex.
        mass = [Q(rng.randrange(-8,9)) for _ in range(n-1)]
        mass = [-sum(mass)]+mass
        cols = [lap(n,e,[Q(int(i==j)) for i in range(n)]) for j in range(1,n)]
        rows = [[c[i] for c in cols] for i in range(1,n)]
        z=[Q(0)]+solve(rows,mass[1:])
        check(lap(n,e,z)==mass)
        # Add a tree to one vertex: Laplacian pushforward cancels new edges.
        v=rng.randrange(n)
        extended=e+[(v,n,Q(1,3)),(n,n+1,Q(2,5))]
        d2=lap(n+2,extended,f+[Q(3),Q(-4)])
        result=d2[:n]
        result[v]+=sum(d2[n:])
        check(result==d)

# Exact piecewise-affine Laurent factor: each order produces
# a jump of minus that order at the zero or pole radius.
for _ in range(15000):
    a=[(rng.randrange(-5,6),rng.randrange(-4,5)) for _ in range(rng.randrange(1,9))]
    affine=rng.randrange(-4,5)
    F=lambda t: affine*t+sum(m*min(t,r) for r,m in a)
    for t in range(-5,6):
        h=Q(1,3)
        left=(F(Q(t))-F(t-h))/h
        right=(F(t+h)-F(Q(t)))/h
        check(right-left==-sum(m for r,m in a if r==t))
        check(left.denominator==right.denominator==1)
# Parallel edge example.
check(lap(2,[(0,1,Q(1)),(0,1,Q(1))],[Q(0),Q(1,2)])==[Q(-1),Q(1)])
# Residue slopes at the unit Gauss point; use additive p-adic values.
def vp(a,p):
    if not a:return 99
    v=0
    while a%p==0:a//=p;v+=1
    return v
for p in (2,3,5,7,11,13):
    for _ in range(1500):
        roots=[(Q(rng.randrange(-p*p,p*p),p**rng.randrange(3)),rng.randrange(-5,6))
               for _ in range(7)]
        vals=lambda a:vp(a.numerator,p)-vp(a.denominator,p)
        orders=[]
        h=Q(1,3)
        for b in range(p):
            F=lambda t:sum(m*min(t,vals(a-b)) for a,m in roots)
            slope=(F(h)-F(0))/h
            order=sum(m for a,m in roots if vals(a-b)>0)
            check(slope==order)
            orders.append(order)
        F=lambda t:sum(m*min(t,vals(a)) for a,m in roots)
        infinity=(F(-h)-F(0))/h
        check(infinity==-sum(m for a,m in roots if vals(a)>=0))
        check(sum(orders)+infinity==0)
print(f"{checks} exact assertions PASS")
