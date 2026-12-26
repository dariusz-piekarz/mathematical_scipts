"""Independent exact checks on signed Tait state sums and matrix-tree minors."""
from collections import Counter
from itertools import combinations
from random import Random
from math import comb
import sympy as sp

rng=Random(8018)

def components(n,edges):
    p=list(range(n))
    def root(i):
        while p[i]!=i:p[i]=p[p[i]];i=p[i]
        return i
    for u,v in edges:p[root(u)]=root(v)
    return len({root(i) for i in range(n)})

def deltamul(out,shift,k,coeff=1):
    for j in range(k+1):
        out[shift+2*k-4*j]+=coeff*(-1)**k*comb(k,j)

def bracket(n,edges,weights):
    result=Counter();phase=Counter();trees=0; span_data=[]
    e=len(edges)
    for mask in range(1<<e):
        subset=[i for i in range(e) if mask>>i&1]
        k=components(n,[edges[i] for i in subset])
        b=2*k-n+len(subset)
        assert b>=1
        exp=-sum(weights)+2*sum(weights[i] for i in subset)
        deltamul(result,exp,b-1)
        if b==1:
            phase[exp%8]+=1
            w=1
            for i in subset:w*=weights[i]
            trees+=w
        span_data.append((len(subset),k))
    return {k:v for k,v in result.items() if v},phase,trees,span_data

def phase_reduce(c):return [c[i]-c[i+4] for i in range(4)]

for case in range(180):
    # At most 4 vertices, every multigraph planar; start with a spanning path.
    n=rng.randrange(1,5)
    edges=[(i,i+1) for i in range(n-1)]
    edges += [tuple(rng.randrange(n) for _ in range(2)) for _ in range(rng.randrange(0,6))]
    if not edges:edges=[(0,0)]
    weights=[rng.choice((-1,1)) for _ in edges]
    poly,phase,trees,data=bracket(n,edges,weights)
    L=sp.zeros(n)
    for (u,v),sgn in zip(edges,weights):
        b=sp.zeros(n,1);b[u]-=1;b[v]+=1
        L+=sgn*b*b.T
    assert all(L.minor_submatrix(r,r).det()==trees for r in range(n))
    # Root A=ζ; each exponent is evaluated modulo 8, ζ^4=-1.
    expected=Counter({(-sum(weights)+2*(n-1))%8:trees})
    assert phase_reduce(phase)==phase_reduce(expected)
    evaluated=Counter()
    for exp,val in poly.items():evaluated[exp%8]+=val
    assert phase_reduce(evaluated)==phase_reduce(expected)
    # Ordinary Tutte rank-nullity expansion independently:
    # (x-1)^a(y-1)^b evaluated at x=-A^-4,y=-A^4.
    ordinary,*_=bracket(n,edges,[1]*len(edges))
    result=Counter()
    for r,k in data:
        a=k-1;b=r-n+k
        # binomial expand independently, not using delta substitution
        for i in range(a+1):
            for j in range(b+1):
                result[2*n-len(edges)-2-4*i+4*j]+=(-1)**(a+b)*comb(a,i)*comb(b,j)
    assert ordinary=={k:v for k,v in result.items() if v}
    if poly:assert max(poly)-min(poly)<=4*len(edges)
    # In no-loop/no-bridge case with positive signs, extreme coefficients survive.
    if all(u!=v and components(n,edges[:i]+edges[i+1:])==1
           for i,(u,v) in enumerate(edges)):
        assert max(ordinary)-min(ordinary)==4*len(edges)
        assert abs(ordinary[max(ordinary)])==abs(ordinary[min(ordinary)])==1

assert sp.Matrix([[3,-2],[-2,3]]).det()==5
assert sp.Matrix([[0,-1],[-1,2]]).det()==-1
print("TWZ08: 180 signed planar multigraphs, all minors, root specialization, Tutte/edge sums, spans and 2 Goeritz examples PASS")
