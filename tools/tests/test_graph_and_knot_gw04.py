"""Finite models for GW04 block decomposition and articulation separators."""
from itertools import combinations
from random import Random
from pathlib import Path
import runpy

def components(vertices,edges):
    unseen=set(vertices);groups=[]
    while unseen:
        u=min(unseen);unseen.remove(u);group={u};q=[u]
        for x in q:
            for a,b in edges:
                y=b if a==x else a if b==x else None
                if y in unseen:unseen.remove(y);group.add(y);q.append(y)
        groups.append(group)
    return groups
def connected(vertices,edges):
    return bool(vertices) and len(components(vertices,edges))==1

def oracle_blocks(n,edges):
    allv=set(range(n));good=[]
    for k in range(1,n+1):
        for tup in combinations(range(n),k):
            S=set(tup)
            if connected(S,edges) and all(len(components(S-{v},edges))<=1 for v in S):good.append(S)
    return [frozenset(S) for S in good if not any(S<T for T in good)]

def block_model(n,edges):
    # Independent equivalence of edges connected by common cycles: union-find
    # implemented from enumeration of all simple cycles by closed DFS.
    E=list(edges);parent=list(range(len(E)));index={e:i for i,e in enumerate(E)}
    def find(i):
        while parent[i]!=i:i=parent[i]
        return i
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b:parent[b]=a
    adj=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E):adj[u].append((v,i));adj[v].append((u,i))
    def dfs(start,path,used,path_edges):
        u=path[-1]
        for v,i in adj[u]:
            if v==start and len(path)>=3:
                for j in path_edges:union(i,j)
            elif v>start and v not in used:dfs(start,path+[v],used|{v},path_edges+[i])
    for s in range(n):dfs(s,[s],{s},[])
    groups={}
    for i,e in enumerate(E):groups.setdefault(find(i),set()).update(e)
    return set(map(frozenset,groups.values()))|{frozenset({v}) for v in range(n) if not adj[v]}

def verify(n,edges):
    V=set(range(n));blocks=oracle_blocks(n,edges);model=block_model(n,edges)
    assert set(blocks)==model
    assert all(len(a&b)<=1 for a,b in combinations(blocks,2))
    assert all(sum(set(e)<=b for b in blocks)==1 for e in edges)
    count=len(components(V,edges));cuts={v for v in V if len(components(V-{v},edges))>count}
    for v in V:
        assert (v in cuts)==(sum(v in b for b in blocks)>=2)
    for b in blocks:
        if len(b)==2:
            e=tuple(sorted(b))
            assert len(components(V,edges-{e}))>count
        if len(b)==1:
            v=next(iter(b));assert all(v not in e for e in edges)
    for e in edges:
        assert (len(components(V,edges-{e}))>count)==(frozenset(e) in blocks)
    # Distinct tagged vertices; compare graph components and exact tree edge criterion.
    nodes={('B',i) for i in range(len(blocks))}|{('Q',v) for v in cuts}
    tree={('B',i):set() for i in range(len(blocks))}|{('Q',v):set() for v in cuts}
    for i,b in enumerate(blocks):
        for v in b&cuts:tree['B',i].add(('Q',v));tree['Q',v].add(('B',i))
    def reach(start,excluded=None):
        seen={start};q=[start]
        for x in q:
            for y in tree[x]-{excluded}:
                if y not in seen:seen.add(y);q.append(y)
        return seen
    unseen=set(nodes);treect=0
    while unseen:
        S=reach(next(iter(unseen)));unseen-=S;treect+=1
        assert sum(len(tree[v]) for v in S)==2*(len(S)-1)
    assert treect==count
    def rep(v):
        return ('Q',v) if v in cuts else ('B',next(i for i,b in enumerate(blocks) if v in b))
    pairs=queries=0
    for component in components(V,edges):
        for u,v in combinations(sorted(component),2):
            pairs+=1;has_sep=False
            for q in component-{u,v}:
                sep=not any({u,v}<=C for C in components(V-{q},edges))
                assert sep==(q in cuts and rep(v) not in reach(rep(u),('Q',q)))
                has_sep|=sep;queries+=1
            assert (not has_sep)==any({u,v}<=b for b in blocks)
    return pairs,queries

def main():
    graphs=pairs=queries=0
    for n in range(6):
        E=list(combinations(range(n),2))
        for mask in range(1<<len(E)):
            edges={e for j,e in enumerate(E) if mask>>j&1}
            a,b=verify(n,edges);graphs+=1;pairs+=a;queries+=b
    rng=Random(404)
    for n in (6,7,8):
        for _ in range(60):
            edges={e for e in combinations(range(n),2) if rng.random()<rng.uniform(.1,.8)}
            a,b=verify(n,edges);graphs+=1;pairs+=a;queries+=b
    print('PASS block graphs / pairs / single-separator queries',graphs,pairs,queries)
    f=runpy.run_path(str(Path(__file__).with_name('test_graph_and_knot_foundations.py')))
    print('PASS Menger',f['test_chapter04_menger']())
if __name__=='__main__':main()
