"""Planar grid rotation boundary walks vs independent dual flood-fill."""
from itertools import product
from random import Random

def cc(V,edges):
    adj={v:set() for v in V}
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    k=0;left=set(V)
    while left:
        k+=1;q=[left.pop()]
        for u in q:
            for v in adj[u]&left:left.remove(v);q.append(v)
    return k,adj

def check(w,h,V,E):
    c,adj=cc(V,E)
    dirs=[(1,0),(0,1),(-1,0),(0,-1)]
    sigma={}
    for v in V:
        neigh=sorted(adj[v],key=lambda u:dirs.index((u[0]-v[0],u[1]-v[1])))
        for i,u in enumerate(neigh):sigma[(v,u)]=(v,neigh[(i+1)%len(neigh)])
    unseen=set(sigma);b=sum(not adj[v] for v in V)
    while unseen:
        b+=1;x=unseen.pop();y=sigma[(x[1],x[0])]
        while y!=x:
            unseen.remove(y);y=sigma[(y[1],y[0])]
    cells={(x,y) for x in range(w-1) for y in range(h-1)}
    outer=(-1,-1);C=cells|{outer};dual=set()
    # Open parts of the complement join across a lattice segment
    # precisely when it is not an edge of the graph.
    for x,y in cells:
        for seg,q in [
            (((x,y),(x+1,y)),(x,y-1)),
            (((x,y+1),(x+1,y+1)),(x,y+1)),
            (((x,y),(x,y+1)),(x-1,y)),
            (((x+1,y),(x+1,y+1)),(x+1,y))]:
            if tuple(sorted(seg)) not in E:
                q=q if q in cells else outer
                if q!=(x,y):dual.add(tuple(sorted(((x,y),q))))
    f,_=cc(C,dual)
    assert len(V)-len(E)+f==1+c
    if V:
        assert b-f==c-1
        assert (b==f)==(c==1)
    else:assert f==1 and b==0

def grid(w,h):
    vs=set(product(range(w),range(h)))
    es=sorted({tuple(sorted((v,(v[0]+dx,v[1]+dy)))) for v in vs for dx,dy in [(1,0),(0,1)] if (v[0]+dx,v[1]+dy) in vs})
    return vs,es
V,es=grid(3,3)
for mask in range(1<<len(es)):
    check(3,3,V,{e for i,e in enumerate(es) if mask>>i&1})
print("4096 exhaustive planar lattice edge subsets PASS")
r=Random(260401)
for _ in range(1000):
    w=h=4;V,es=grid(w,h);V={v for v in V if r.random()<.75}
    E={e for e in es if set(e)<=V and r.random()<.6}
    check(w,h,V,E)
print("1000 random lattice subgraphs: Euler, boundary/face counts, cellular criterion PASS")
