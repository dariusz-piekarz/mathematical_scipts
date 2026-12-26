"""Finite models for simultaneous Boruvka choices and maximum-weight path jumps."""
from itertools import combinations, product
from random import Random
from math import ceil, log2
from test_graph_and_knot_mst import connected_components, exhaustive_oracle, spanning, kruskal

def key(e):
    return e[2], e[0], e[1]

def boruvka(n, edges):
    forest = []
    phases = 0
    original,_ = connected_components(n, edges)
    while True:
        labels, old_count = connected_components(n, forest)
        choice = {}
        for e in edges:
            a,b = (labels[x] for x in e[:2])
            if a == b:
                continue
            for c in (a,b):
                if c not in choice or key(e) < key(choice[c]):
                    choice[c] = e
        if not choice:
            break
        chosen = set(choice.values())
        forest += sorted(chosen, key=key)
        new, cnt = connected_components(n, forest)
        assert len(forest) == n-cnt and cnt < old_count
        for group in set(original):
            before = len({labels[v] for v in range(n) if original[v]==group})
            after = len({new[v] for v in range(n) if original[v]==group})
            assert after <= max(1,before//2)
        phases += 1
    assert phases <= (ceil(log2(n)) if n else 0)
    assert spanning(n, edges, forest)
    return forest, phases

def check_small(n, edges):
    forest, _ = boruvka(n, edges)
    val,candidates = exhaustive_oracle(n,edges)
    assert sum(e[2] for e in forest)==val
    rank = {e[:2]:i for i,e in enumerate(sorted(edges,key=key))}
    canonical = min(candidates,key=lambda f:sorted(rank[e] for e in f))
    assert {e[:2] for e in forest} == canonical

def path_tables(n, forest):
    adj=[[] for _ in range(n)]
    for u,v,w in forest:
        adj[u].append((v,w)); adj[v].append((u,w))
    par=list(range(n)); depth=[-1]*n; weights=[float('-inf')]*n; root=[-1]*n
    for r in range(n):
        if depth[r]>=0: continue
        root[r]=r; depth[r]=0; stack=[r]
        while stack:
            u=stack.pop()
            for v,w in adj[u]:
                if depth[v]<0:
                    root[v]=r; depth[v]=depth[u]+1; par[v]=u; weights[v]=w; stack.append(v)
    up=[par]; mx=[weights]
    for _ in range(n.bit_length()):
        prev=up[-1]; old=mx[-1]
        up.append([prev[prev[v]] for v in range(n)])
        mx.append([max(old[v],old[prev[v]]) for v in range(n)])
    def query(a,b):
        assert root[a]==root[b]
        if depth[a]<depth[b]: a,b=b,a
        answer=float('-inf')
        gap=depth[a]-depth[b]
        for j in range(len(up)):
            if (gap>>j)&1:
                answer=max(answer,mx[j][a]); a=up[j][a]
        if a==b: return answer
        for j in reversed(range(len(up))):
            if up[j][a]!=up[j][b]:
                answer=max(answer,mx[j][a],mx[j][b]); a,b=up[j][a],up[j][b]
        return max(answer,mx[0][a],mx[0][b])
    return query, adj, root

def path_oracle(adj,a,b):
    stack=[(a,-1,float('-inf'))]
    while stack:
        u,parent,best=stack.pop()
        if u==b: return best
        stack.extend((v,u,max(best,w)) for v,w in adj[u] if v!=parent)
    raise AssertionError("disconnected query")

if __name__=='__main__':
    total=0
    for n in range(5):
        pairs=list(combinations(range(n),2))
        for values in product((None,-1,0,2),repeat=len(pairs)):
            edges=[(u,v,w) for (u,v),w in zip(pairs,values) if w is not None]
            check_small(n,edges)
            total+=1
    rng=Random(39047); larger=queries=0
    for n in range(1,51):
        for _ in range(20):
            edges=[(u,v,rng.randrange(-5,6)) for u,v in combinations(range(n),2) if rng.random()<0.13]
            rng.shuffle(edges)
            forest,_=boruvka(n,edges)
            assert set(forest)==set(kruskal(n,edges))
            larger+=1
            query,adj,root=path_tables(n,forest)
            for _ in range(60):
                a,b=rng.randrange(n),rng.randrange(n)
                if root[a]==root[b]:
                    assert query(a,b)==path_oracle(adj,a,b); queries+=1
    print(f"PASS Boruvka exhaustive {total}, larger {larger}, independent path queries {queries}")
