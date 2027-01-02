"""Finite exact regression: Schur estimates, mixed norm and adjoint."""
from itertools import product
from fractions import Fraction as Q
count=0
def check(c):
    global count
    assert c
    count+=1
# Schur, including weights g^2 and h^2 for p=2, with unequal measures.
for K in product((-1,0,1), repeat=4):
    for wx,wy in [((1,1),(1,1)),((1,2),(2,3))]:
        for g,h in [((1,1),(1,1)),((1,2),(2,1)),((2,3),(1,3))]:
            A=max(sum(Q(abs(K[2*i+j])*wy[j]*h[j],g[i]) for j in range(2)) for i in range(2))
            B=max(sum(Q(abs(K[2*i+j])*wx[i]*g[i],h[j]) for i in range(2)) for j in range(2))
            for u in product(range(-2,3),repeat=2):
                v=[sum(K[2*i+j]*u[j]*wy[j] for j in range(2)) for i in range(2)]
                check(sum(v[i]**2*wx[i] for i in range(2))<=A*B*sum(u[j]**2*wy[j] for j in range(2)))
                row2=[sum(K[2*i+j]**2*wy[j] for j in range(2)) for i in range(2)]
                check(sum(v[i]**2*wx[i] for i in range(2))<=sum(row2[i]*wx[i] for i in range(2))*sum(u[j]**2*wy[j] for j in range(2)))
                for t in product((-1,0,1),repeat=2):
                    w=[sum(K[2*i+j]*t[i]*wx[i] for i in range(2)) for j in range(2)]
                    check(sum(v[i]*t[i]*wx[i] for i in range(2))==sum(u[j]*w[j]*wy[j] for j in range(2)))
# Exact norm on discrete rank-one examples, p=q=2: norm squared.
for a,b in product(product(range(-2,3),repeat=2),repeat=2):
    if b==(0,0): continue
    K=[a[i]*b[j] for i in range(2) for j in range(2)]
    v=[sum(K[2*i+j]*b[j] for j in range(2)) for i in range(2)]
    check(sum(x*x for x in v)==sum(x*x for x in a)*sum(x*x for x in b)**2)
# Complex conjugation, exact Gaussian integers using pairs.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def adj(x): return x[0],-x[1]
def gs(xs):
    z=(0,0)
    for x in xs:z=add(z,x)
    return z
vals=((0,0),(1,0),(0,1),(-1,1))
for K in product(vals,repeat=4):
    for u,v in product(product(vals,repeat=2),repeat=2):
        Au=[gs(mul(K[2*i+j],u[j]) for j in range(2)) for i in range(2)]
        Av=[gs(mul(adj(K[2*i+j]),v[i]) for i in range(2)) for j in range(2)]
        check(gs(mul(Au[i],adj(v[i])) for i in range(2))==gs(mul(u[j],adj(Av[j])) for j in range(2)))
print(f'RC-02: {count} exact checks PASS')
