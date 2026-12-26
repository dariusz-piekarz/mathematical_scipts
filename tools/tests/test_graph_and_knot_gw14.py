"""Finite models for GW14: Reeb graph counts, critical fibers, two height metrics."""
from collections import defaultdict, Counter
from itertools import combinations
from math import acos, cos, pi, isclose
from random import Random
from heapq import heappop, heappush

def chain(g,twisted=0):
    # Height-ordered graph: g split/merge pairs, then twisted saddle events.
    heights=[0]; ed=[]; prev=0
    for _ in range(g):
        a,b=len(heights),len(heights)+1
        heights.extend((a,b));ed.extend(((prev,a),(a,b),(a,b)));prev=b
    for _ in range(twisted):
        a=len(heights);heights.append(a);ed.append((prev,a));prev=a
    t=len(heights);heights.append(t);ed.append((prev,t))
    return heights,ed

def adjacencies(n,edges):
    adj=[set() for _ in range(n)]
    for u,v in edges: adj[u].add(v);adj[v].add(u)
    return adj

def reach(adj,u,v,allowed):
    seen={u};work=[u]
    while work:
        x=work.pop()
        if x==v:return True
        for y in adj[x]&allowed-seen:
            seen.add(y);work.append(y)
    return False

def simple_paths(adj,u,v):
    def go(x,path):
        if x==v:
            yield path;return
        for y in adj[x]-set(path):
            yield from go(y,path+[y])
    return go(u,[u])

def path_length(h,path):return sum(abs(h[u]-h[v]) for u,v in zip(path,path[1:]))
def path_range(h,path):return max(h[x] for x in path)-min(h[x] for x in path)

def dijkstra(h,adj,u,v):
    ds={u:0};heap=[(0,u)]
    while heap:
        d,x=heappop(heap)
        if d!=ds[x]:continue
        if x==v:return d
        for y in adj[x]:
            new=d+abs(h[x]-h[y])
            if new<ds.get(y,float('inf')):
                ds[y]=new;heappush(heap,(new,y))
    raise AssertionError('Disconnected')

def threshold_range(h,adj,u,v):
    lower,upper=sorted((h[u],h[v]))
    candidates=[]
    for a in set(h):
        if a>lower: continue
        for b in set(h):
            if b<upper: continue
            if reach(adj,u,v,{i for i,x in enumerate(h) if a<=x<=b}):
                candidates.append(b-a)
    return min(candidates)

def test_graphs():
    rng=Random(140)
    counts=pairs=triangles=0
    for g in range(1,9):
        for s2 in range(5):
            H,E=chain(g,s2)
            v=len(H); e=len(E)
            deg=Counter(x for edge in E for x in edge)
            assert Counter(deg.values())==Counter({1:2,3:2*g})+Counter({2:s2})
            assert e-v+1==g
            chi=2-2*g-s2
            h=2-chi
            assert e-v+1==(h-s2)//2 and (h-s2)%2==0
            counts+=1
    for _ in range(130):
        g=rng.randrange(1,5);H,E=chain(g)
        # Subdivide two arbitrarily chosen edges; keep distinct heights except
        # deliberately allow equal heights on separate branches.
        H=[10*x for x in H]
        for j in range(3):
            idx=rng.randrange(len(E));u,v=E.pop(idx);a=len(H)
            H.append((H[u]+H[v])/2);E.extend(((u,a),(a,v)))
        adj=adjacencies(len(H),E)
        n=len(H)
        for u,v in combinations(range(n),2):
            paths=list(simple_paths(adj,u,v))
            L=min(path_length(H,p) for p in paths)
            R=min(path_range(H,p) for p in paths)
            assert L==dijkstra(H,adj,u,v)
            assert R==threshold_range(H,adj,u,v)
            assert 0<R<=L and R>=abs(H[u]-H[v])
            assert (L==abs(H[u]-H[v]))==any(
                all(H[a]<=H[b] for a,b in zip(p,p[1:])) or all(H[a]>=H[b] for a,b in zip(p,p[1:]))
                for p in paths)
            pairs+=1
        for _ in range(12):
            u,v,w=rng.sample(range(n),3)
            assert threshold_range(H,adj,u,w)<=threshold_range(H,adj,u,v)+threshold_range(H,adj,v,w)
            triangles+=1
    return counts,pairs,triangles

def test_torus():
    checks=0
    for i in range(1,101):
        h=i/51
        assert 0<h<2
        a=acos(h-1)
        for j in range(21):
            u=-a+2*a*j/20
            z=max(-1,min(1,h-cos(u)))
            v=acos(z)
            assert isclose(cos(u)+cos(v),h,abs_tol=1e-12)
            assert isclose(cos(u+pi)+cos(v+pi),-h,abs_tol=1e-12)
            checks+=1
    # h=0: two circles parametrized by v=pi±u.
    for i in range(100):
        u=2*pi*i/100
        assert isclose(cos(u)+cos(pi+u),0,abs_tol=1e-12)
        assert isclose(cos(u)+cos(pi-u),0,abs_tol=1e-12)
        checks+=1
    # Three endpoint pairings of four rays incident to a single saddle.
    for pairs in (((1,2),(3,4)),((1,3),(2,4)),((1,4),(2,3))):
        E=[(0,k) for k in range(1,5)]+list(pairs)
        adj=adjacencies(5,E)
        assert all(reach(adj,0,k,set(range(5))) for k in range(5))
        assert len(E)-5+1==2
        assert len(adj[0])==4 and all(len(adj[k])==2 for k in range(1,5))
    return checks,3

if __name__=="__main__":
    print("GW14 genus models, metric pairs, range triangles:",test_graphs())
    print("GW14 non-simple torus samples, critical-fiber pairings:",test_torus())
