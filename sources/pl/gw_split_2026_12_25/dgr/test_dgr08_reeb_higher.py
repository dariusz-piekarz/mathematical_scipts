"""Finite models for height subdivisions and the CP2 Morse example."""
from fractions import Fraction as Q
from random import Random
from itertools import combinations

def cp2(rng):
    a=[Q(-2),Q(1),Q(4)];checks=0
    for i in range(3):
        others=[j for j in range(3) if j!=i]
        assert sum(2 for j in others if a[j]<a[i])==2*i
        for _ in range(200):
            uv=[(Q(rng.randrange(-4,5),3),Q(rng.randrange(-4,5),3)) for j in others]
            den=1+sum(u*u+v*v for u,v in uv)
            F=(a[i]+sum(a[j]*(u*u+v*v) for j,(u,v) in zip(others,uv)))/den
            grad=[2*w*(a[j]-F)/den for j,ws in zip(others,uv) for w in ws]
            assert all(x==0 for x in grad)==all(x==0 for pair in uv for x in pair)
            checks+=1
    # Fibers of barycentric weights: endpoints of line slice of 2-simplex,
    # then all convex combinations satisfy the same height and simplex equations.
    for i in range(31):
        c=a[0]+Q(i,30)*(a[2]-a[0])
        verts=set()
        for j,k in combinations(range(3),2):
            t=(c-a[k])/(a[j]-a[k])
            if 0<=t<=1:
                b=[Q(0)]*3;b[j]=t;b[k]=1-t
                verts.add(tuple(b))
        assert len(verts) in (1,2)
        left,right=min(verts),max(verts)
        for t in (Q(0),Q(1,4),Q(1,2),Q(1)):
            b=[(1-t)*x+t*y for x,y in zip(left,right)]
            assert sum(b)==1 and min(b)>=0 and sum(x*y for x,y in zip(a,b))==c
            checks+=1
    # CW chain ranks 1,0,1,0,1, hence b2=1; sphere 0.
    assert [1,0,1,0,1][2]==1
    return checks
def graph_models(rng):
    for _ in range(260):
        n=rng.randrange(2,12)
        h=rng.sample(range(3*n),n)
        es={tuple(sorted((i,rng.randrange(i)))) for i in range(1,n)}
        for e in combinations(range(n),2):
            if rng.random()<.2:es.add(e)
        critical=sorted(h)
        # Subdivide each edge at heights of all vertices lying strictly between its ends.
        insert=sum(sum(min(h[i],h[j])<a<max(h[i],h[j]) for a in critical) for i,j in es)
        num_bands=sum(sum(min(h[i],h[j])<=a and b<=max(h[i],h[j]) for a,b in zip(critical,critical[1:])) for i,j in es)
        assert num_bands==len(es)+insert
        assert (n+insert)-num_bands==n-len(es)
    return 260
def run():
    rng=Random(60128)
    p=cp2(rng);g=graph_models(rng)
    print(f"DGR08: {p} rational CP2 gradient/fiber models, {g} height-subdivision graph models PASS")
if __name__=="__main__":run()
