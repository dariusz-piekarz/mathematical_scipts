"""Directed SCC/Kahn and edge-stack block regressions for GW37."""
from itertools import combinations,product
from random import Random
from pathlib import Path
import runpy

def reach(out,s):
    seen={s};q=[s]
    for v in q:
        for w in out[v]:
            if w not in seen:seen.add(w);q.append(w)
    return seen

def oracle_scc(n,E):
    out=[[] for _ in range(n)]
    for v,w in E:out[v].append(w)
    R=[reach(out,v) for v in range(n)]
    return {frozenset(w for w in range(n) if w in R[v] and v in R[w]) for v in range(n)}

def kosaraju(n,E):
    out=[[] for _ in range(n)];rev=[[] for _ in range(n)]
    for u,v in E:out[u].append(v);rev[v].append(u)
    seen=set();order=[]
    def dfs(v):
        seen.add(v)
        for w in out[v]:
            if w not in seen:dfs(w)
        order.append(v)
    for v in range(n):
        if v not in seen:dfs(v)
    seen=set();result=[]
    def collect(v,C):
        seen.add(v);C.add(v)
        for w in rev[v]:
            if w not in seen:collect(w,C)
    for v in order[::-1]:
        if v not in seen:C=set();collect(v,C);result.append(frozenset(C))
    return result

def tarjan(n,E):
    out=[[] for _ in range(n)]
    for u,v in E:out[u].append(v)
    idx={};low={};stack=[];on=set();result=[]
    def visit(v):
        idx[v]=low[v]=len(idx);stack.append(v);on.add(v)
        for w in out[v]:
            if w not in idx:visit(w);low[v]=min(low[v],low[w])
            elif w in on:low[v]=min(low[v],idx[w])
        if low[v]==idx[v]:
            C=set()
            while True:
                w=stack.pop();on.remove(w);C.add(w)
                if w==v:break
            result.append(frozenset(C))
    for v in range(n):
        if v not in idx:visit(v)
    return result

def kahn(n,E):
    out=[[] for _ in range(n)];degree=[0]*n
    for u,v in E:out[u].append(v);degree[v]+=1
    q=[v for v in range(n) if not degree[v]]
    for u in q:
        for v in out[u]:
            degree[v]-=1
            if not degree[v]:q.append(v)
    return q if len(q)==n else None

def test_directed():
    count=pairs=0;rng=Random(37)
    def check(n,E):
        nonlocal count,pairs
        want=oracle_scc(n,E);k=kosaraju(n,E);t=tarjan(n,E);assert set(k)==want==set(t)
        km={v:i for i,C in enumerate(k) for v in C};tm={v:i for i,C in enumerate(t) for v in C}
        cond={(km[u],km[v]) for u,v in E if km[u]!=km[v]}
        assert all(i<j for i,j in cond)
        assert all(tm[u]>tm[v] for u,v in E if tm[u]!=tm[v])
        assert kahn(len(k),cond) is not None
        dag=all(len(C)==1 for C in want) and not any(u==v for u,v in E)
        order=kahn(n,E);assert (order is not None)==dag
        if dag:
            p={v:i for i,v in enumerate(order)}
            assert all(p[u]<p[v] for u,v in E)
        count+=1;pairs+=len(E)
    for n in range(5):
        e=[(u,v) for u in range(n) for v in range(n) if n<=3 or u!=v]
        for mask in range(1<<len(e)):check(n,[a for i,a in enumerate(e) if mask>>i&1])
    for n in (5,8,12,20):
        for _ in range(100):
            E=[(u,v) for u in range(n) for v in range(n) if rng.random()<.2]
            E+=E[:min(3,len(E))]
            check(n,E)
    print('PASS directed graphs / inspected arcs',count,pairs)

def blocks_dfs(n,E):
    out=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E):out[u].append((v,i));out[v].append((u,i))
    tin={};low={};stack=[];blocks=[]
    def dfs(v,pe=None):
        tin[v]=low[v]=len(tin)
        for w,e in out[v]:
            if e==pe:continue
            if w not in tin:
                stack.append(e);dfs(w,e);low[v]=min(low[v],low[w])
                if low[w]>=tin[v]:
                    C=set()
                    while True:
                        j=stack.pop();C.update(E[j])
                        if j==e:break
                    blocks.append(frozenset(C))
            elif tin[w]<tin[v]:
                stack.append(e);low[v]=min(low[v],tin[w])
    for v in range(n):
        if v not in tin:
            if not out[v]:blocks.append(frozenset({v}))
            dfs(v);assert not stack
    return set(blocks)

def test_blocks():
    oracle=runpy.run_path(str(Path(__file__).with_name('test_graph_and_knot_gw04.py')))['oracle_blocks']
    cnt=0;rng=Random(3701)
    for n in range(6):
        E=list(combinations(range(n),2))
        for mask in range(1<<len(E)):
            edges={e for j,e in enumerate(E) if mask>>j&1}
            assert blocks_dfs(n,list(edges))==set(oracle(n,edges));cnt+=1
    for n in (6,7,8):
        for _ in range(60):
            E={e for e in combinations(range(n),2) if rng.random()<.4}
            a=list(E);rng.shuffle(a)
            assert blocks_dfs(n,a)==set(oracle(n,E));cnt+=1
    print('PASS edge-stack block oracle graphs',cnt)
if __name__=='__main__':
    test_directed();test_blocks()
