"""Finite models for graph-geodesic uniqueness and local isometry of covers."""
from collections import deque
from itertools import combinations
from random import Random

def graph(n,edges):
    adj=[[] for _ in range(n)]
    for u,v in edges:
        adj[u].append(v);adj[v].append(u)
    return adj

def bfs(adj,s):
    D=[None]*len(adj);paths=[0]*len(adj);D[s]=0;paths[s]=1;q=deque([s])
    while q:
        u=q.popleft()
        for v in adj[u]:
            d=D[u]+1
            if D[v] is None:D[v]=d;paths[v]=paths[u];q.append(v)
            elif D[v]==d:paths[v]+=paths[u]
    return D,paths

def subdivide(n,edges,k):
    chains=[];ends=[];adj=[[] for _ in range(n)]
    for u,v in edges:
        chain=[u]
        for j in range(1,k):
            chain.append(len(adj));adj.append([]);ends.append((u,v,j))
        chain.append(v);chains.append(chain)
        for a,b in zip(chain,chain[1:]):adj[a].append(b);adj[b].append(a)
    return adj,chains,ends

def metric_model(n,edges,k=4):
    adj,chains,_=subdivide(n,edges,k);base=graph(n,edges)
    bd=[bfs(base,v)[0] for v in range(n)]
    points=[(v,v,0,-1) for v in range(n)]
    for i,(u,v) in enumerate(edges):
        points.extend((u,v,j,i) for j in range(1,k))
    def choices(P):
        u,v,j,i=P
        return [(u,0)] if i==-1 else [(u,j),(v,k-j)]
    nonunique=False;checks=0
    for i,P in enumerate(points):
        distances,counts=bfs(adj,i)
        for j,Q in enumerate(points):
            expected=min(a+b+k*bd[u][v] for u,a in choices(P) for v,b in choices(Q))
            if P[3]==Q[3] and P[3]>=0:expected=min(expected,abs(P[2]-Q[2]))
            assert distances[j]==expected
            nonunique |= counts[j]>1
            checks+=1
    assert nonunique == (len(edges)>=n)
    return checks

def covers(n,edges,d,rng,k=8):
    perms=[];lift=[]
    for u,v in edges:
        perm=list(range(d));rng.shuffle(perm);perms.append(perm)
        for i,j in enumerate(perm):lift.append((u*d+i,v*d+j))
    base,base_chains,_=subdivide(n,edges,k)
    cov,cov_chains,_=subdivide(n*d,lift,k)
    projection=[v//d for v in range(n*d)]+[None]*(len(cov)-n*d)
    for e in range(len(edges)):
        for sheet in range(d):
            for x in range(1,k):
                projection[cov_chains[e*d+sheet][x]]=base_chains[e][x]
    assert all(v is not None for v in projection)
    checks=small=0
    roots=rng.sample(range(len(cov)),min(12,len(cov)))
    for a in roots:
        da,_=bfs(cov,a);db,_=bfs(base,projection[a])
        for v in range(len(cov)):
            if da[v] is not None:
                assert db[projection[v]]<=da[v];checks+=1
        ball=[v for v in range(len(cov)) if da[v] is not None and da[v]<=1]
        assert len({projection[v] for v in ball})==len(ball)
        for u,v in combinations(ball,2):
            assert bfs(cov,u)[0][v]==bfs(base,projection[u])[0][projection[v]]
            small+=1
    return checks,small

if __name__=="__main__":
    rng=Random(7001);g=metric=cover=local=0
    for n in range(1,8):
        for typ in range(70):
            edges=[(v,rng.randrange(v)) for v in range(1,n)]
            for _ in range(rng.randrange(0,5)):
                if typ%3:edges.append((rng.randrange(n),rng.randrange(n)))
            metric+=metric_model(n,edges);g+=1
            a,b=covers(n,edges,rng.randrange(1,4),rng);cover+=a;local+=b
    print(f"PASS graph metric/geodesic uniqueness: {g} graphs, {metric} pairs")
    print(f"PASS covering projection: {cover} global pairs, {local} local pairs")
