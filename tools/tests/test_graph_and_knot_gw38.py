"""Independent finite models for GW38: 0-1 BFS, weighted DAG, Floyd negative pairs."""
from collections import deque
from itertools import product, permutations
from math import inf
from random import Random
from pathlib import Path
import runpy

def simple_oracle(n,E,s):
    out=[[] for _ in range(n)]
    for u,v,w in E:out[u].append((v,w))
    d=[inf]*n
    def dfs(v,cost,seen):
        d[v]=min(d[v],cost)
        for w,c in out[v]:
            if w not in seen:dfs(w,cost+c,seen|{w})
    dfs(s,0,{s})
    return d

def zero_one(n,E,s):
    out=[[] for _ in range(n)]
    for u,v,w in E:out[u].append((v,w))
    d=[inf]*n;d[s]=0;q=deque([(0,s)]);settled=set();pushes=1
    while q:
        keys=[k for k,_ in q]
        assert keys==sorted(keys) and keys[-1]-keys[0]<=1
        k,u=q.popleft()
        if u in settled or k!=d[u]:continue
        assert k==min(d[v] for v in range(n) if v not in settled)
        settled.add(u)
        for v,w in out[u]:
            if v not in settled and k+w<d[v]:
                d[v]=k+w;pushes+=1
                if w==0:q.appendleft((d[v],v))
                else:q.append((d[v],v))
    assert pushes<=len(E)+1
    return d

def dag(n,E,s,order):
    pos={v:i for i,v in enumerate(order)}
    assert all(pos[u]<pos[v] for u,v,w in E)
    out=[[] for _ in range(n)]
    for u,v,w in E:out[u].append((v,w))
    d=[inf]*n;d[s]=0
    for u in order:
        for v,w in out[u]:d[v]=min(d[v],d[u]+w)
    return d

def floyd(n,E):
    d=[[0 if i==j else inf for j in range(n)] for i in range(n)]
    for u,v,w in E:d[u][v]=min(d[u][v],w)
    for k in range(n):
        old=d;d=[[min(old[i][j],old[i][k]+old[k][j]) for j in range(n)] for i in range(n)]
    return [[-inf if any(d[i][k]<inf and d[k][k]<0 and d[k][j]<inf for k in range(n)) else d[i][j] for j in range(n)] for i in range(n)]

def negative_oracle(n,E):
    W={(u,v):w for u,v,w in E}
    ds=[simple_oracle(n,E,s) for s in range(n)]
    bad=set()
    # Enumerate simple directed cycles independently from dynamic programming.
    for k in range(2,n+1):
        for p in permutations(range(n),k):
            if min(p)!=p[0]:continue
            cycle=[(p[i],p[(i+1)%k]) for i in range(k)]
            if all(e in W for e in cycle) and sum(W[e] for e in cycle)<0:bad.update(p)
    return [[-inf if any(ds[i][k]<inf and ds[k][j]<inf for k in bad) else ds[i][j] for j in range(n)] for i in range(n)]

def main():
    zc=dc=fc=0
    e=[(u,v) for u in range(3) for v in range(3) if u!=v]
    for ws in product((None,0,1),repeat=len(e)):
        E=[(u,v,w) for (u,v),w in zip(e,ws) if w is not None]
        for s in range(3):assert zero_one(3,E,s)==simple_oracle(3,E,s);zc+=1
    rng=Random(38)
    for n in (4,6,8):
        for _ in range(100):
            E=[(u,v,rng.randrange(2)) for u in range(n) for v in range(n) if u!=v and rng.random()<.25]
            s=rng.randrange(n);assert zero_one(n,E,s)==simple_oracle(n,E,s);zc+=1
    e=[(u,v) for u in range(4) for v in range(u+1,4)]
    for ws in product((None,-2,0,3),repeat=len(e)):
        E=[(u,v,w) for (u,v),w in zip(e,ws) if w is not None]
        for s in range(4):assert dag(4,E,s,[0,1,2,3])==simple_oracle(4,E,s);dc+=1
    for n in (5,8,12):
        for _ in range(80):
            order=list(range(n));rng.shuffle(order);E=[(u,v,rng.randrange(-6,7)) for i,u in enumerate(order) for v in order[i+1:] if rng.random()<.3]
            s=rng.randrange(n);assert dag(n,E,s,order)==simple_oracle(n,E,s);dc+=1
    e=[(u,v) for u in range(3) for v in range(3) if u!=v]
    for ws in product((None,-2,0,3),repeat=len(e)):
        E=[(u,v,w) for (u,v),w in zip(e,ws) if w is not None]
        assert floyd(3,E)==negative_oracle(3,E);fc+=1
    for n in (4,5,6):
        for _ in range(90):
            E=[(u,v,rng.randrange(-3,4)) for u in range(n) for v in range(n) if u!=v and rng.random()<.3]
            assert floyd(n,E)==negative_oracle(n,E);fc+=1
    print('PASS 0-1 source cases / weighted DAG source cases / all-pairs negative propagation graphs',zc,dc,fc)
if __name__=='__main__':main()
