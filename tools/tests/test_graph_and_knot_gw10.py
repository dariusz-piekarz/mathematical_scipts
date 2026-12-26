"""Finite independent checks and constructive color algorithms for GW10."""
from itertools import combinations
from random import Random
from collections import deque


def adj(n, edges):
    A=[set() for _ in range(n)]
    for x,y in edges:A[x].add(y);A[y].add(x)
    return A


def connected(A, excluded=()):
    S=set(range(len(A)))-set(excluded)
    if not S:return False
    seen={next(iter(S))};q=list(seen)
    for x in q:
        for y in A[x]&S:
            if y not in seen:seen.add(y);q.append(y)
    return seen==S


def reverse_bfs(A, root, excluded=()):
    S=set(range(len(A)))-set(excluded)
    seen={root};q=[root]
    for x in q:
        for y in A[x]&S:
            if y not in seen:seen.add(y);q.append(y)
    assert seen==S
    return q[::-1]


def vertex_colorable(A,k,lists=None):
    if lists is None:lists=[set(range(k)) for _ in A]
    order=sorted(range(len(A)),key=lambda x:-len(A[x]))
    out={}
    def dfs(i):
        if i==len(A):return True
        x=order[i]
        for c in lists[x]-{out[y] for y in A[x] if y in out}:
            out[x]=c
            if dfs(i+1):return True
            del out[x]
        return False
    return dfs(0)


def brooks(A):
    if not connected(A):return None
    n=len(A);D=max(map(len,A))
    if n==D+1 and all(len(a)==D for a in A):return None
    if D==2 and all(len(a)==2 for a in A) and n%2:return None
    if D<2:return None
    def greedy(order,colors):
        for x in order:
            new=set(range(D))-{colors[y] for y in A[x] if y in colors}
            assert new;colors[x]=min(new)
        return colors
    lows=[x for x in range(n) if len(A[x])<D]
    if lows:
        out=greedy(reverse_bfs(A,lows[0]),{})
    elif D==2:
        out={x:i%2 for i,x in enumerate(reverse_bfs(A,0))}
        # BFS depth parity, not BFS index, for even cycle.
        d={0:0};q=[0]
        for x in q:
            for y in A[x]:
                if y not in d:d[y]=d[x]+1;q.append(y)
        out={x:j%2 for x,j in d.items()}
    else:
        cut=next((v for v in range(n) if not connected(A,[v])),None)
        if cut is not None:
            components=[];remaining=set(range(n))-{cut}
            while remaining:
                q=[next(iter(remaining))];seen=set(q)
                for x in q:
                    for y in A[x]&remaining:
                        if y not in seen:seen.add(y);q.append(y)
                components.append(seen);remaining-=seen
            out={}
            for S in components:
                excluded=set(range(n))-S-{cut}
                local=greedy(reverse_bfs(A,cut,excluded),{})
                a=local[cut]
                for x,j in local.items():out[x]=0 if j==a else a if j==0 else j
        else:
            # Search the lemma's pair independently of the block-cut argument.
            pair=next(((a,v,b) for v in range(n) for a,b in combinations(A[v],2)
                       if b not in A[a] and connected(A,[a,b])),None)
            assert pair is not None
            a,v,b=pair
            out=greedy(reverse_bfs(A,v,[a,b]),{a:0,b:0})
    assert len(out)==n and all(out[x]!=out[y] for x in range(n) for y in A[x])
    assert max(out.values())<D
    return out


def incident(n,edges):
    I=[[] for _ in range(n)]
    for i,(x,y) in enumerate(edges):I[x].append(i);I[y].append(i)
    return I


def check_edge(I,colors):
    for row in I:
        vals=[colors[e] for e in row if e in colors]
        assert len(vals)==len(set(vals))


def exact_edge(I, k):
    es=sorted({e for row in I for e in row});N={e:set() for e in es}
    for row in I:
        for e in row:N[e].update(set(row)-{e})
    order=sorted(es,key=lambda e:-len(N[e])); C={}
    def dfs(i):
        if i==len(order):return True
        e=order[i]
        for c in set(range(k))-{C[f] for f in N[e] if f in C}:
            C[e]=c
            if dfs(i+1):return True
            del C[e]
        return False
    return dfs(0)


def component(n,edges,I,colors,x,a,b):
    S={x};q=[x];F=set()
    for v in q:
        for e in I[v]:
            if colors.get(e) in (a,b):
                F.add(e);u,w=edges[e];z=w if u==v else u
                if z not in S:S.add(z);q.append(z)
    return S,F


def take_missing(I,C,x,k):
    return min(set(range(k))-{C[e] for e in I[x] if e in C})


def vizing(n,edges):
    I=incident(n,edges);D=max(map(len,I));C={};stats=[0,0,0]
    for target,(x,y) in enumerate(edges):
        # x->neighbor bijection on its incident edges because G is simple.
        fan=[target];used={y}
        while True:
            last=edges[fan[-1]][0] if edges[fan[-1]][1]==x else edges[fan[-1]][1]
            missing=set(range(D+1))-{C[e] for e in I[last] if e in C}
            ext=next((e for e in I[x] if e in C and C[e] in missing
                      and (edges[e][0] if edges[e][1]==x else edges[e][1]) not in used),None)
            if ext is None:break
            fan.append(ext);used.add(edges[ext][0] if edges[ext][1]==x else edges[ext][1])
        partners=[edges[e][0] if edges[e][1]==x else edges[e][1] for e in fan]
        b=take_missing(I,C,partners[-1],D+1);a=take_missing(I,C,x,D+1)
        if b not in {C[e] for e in I[x] if e in C}:
            j=len(fan)-1;stats[0]+=1
        else:
            q=next(j for j,e in enumerate(fan) if C.get(e)==b)
            assert q>=1
            S,F=component(n,edges,I,C,x,a,b)
            for e in F:C[e]=b if C[e]==a else a
            check_edge(I,C)
            if partners[q-1] not in S:
                j=q-1;stats[1]+=1
            else:
                assert partners[-1] not in S
                j=len(fan)-1;stats[2]+=1
        for i in range(1,j+1):
            c=C.pop(fan[i]);assert c not in {C[e] for e in I[partners[i-1]] if e in C}
            C[fan[i-1]]=c;check_edge(I,C)
        assert b not in {C[e] for v in (x,partners[j]) for e in I[v] if e in C}
        C[fan[j]]=b;check_edge(I,C)
        assert set(C)==set(range(target+1))
    assert len(C)==len(edges)
    return stats


def konig(n, edges):
    I=incident(n,edges);D=max(map(len,I));C={}
    for e,(x,y) in enumerate(edges):
        a,b=take_missing(I,C,x,D),take_missing(I,C,y,D)
        if b in {C[f] for f in I[x] if f in C}:
            S,F=component(n,edges,I,C,x,a,b)
            assert y not in S
            for f in F:C[f]=b if C[f]==a else a
        C[e]=b;check_edge(I,C)
    assert len(C)==len(edges)


def audit():
    r=Random(10105)
    bcount=vcases=edge_cases=0;stats=[0,0,0]
    for n in range(1,6):
        E=list(combinations(range(n),2))
        for mask in range(1<<len(E)):
            edges=[e for i,e in enumerate(E) if mask>>i&1]
            A=adj(n,edges)
            if brooks(A) is not None:bcount+=1
            I=incident(n,edges);D=max(map(len,I))
            for j,c in enumerate(vizing(n,edges)):stats[j]+=c
            assert exact_edge(I,D+1)
            if edges and exact_edge(I,D):edge_cases+=1
            vcases+=1
    # Random larger graphs and regular examples, both hard and easy cases.
    for _ in range(350):
        n=r.randrange(6,13)
        edges=[e for e in combinations(range(n),2) if r.random()<.45]
        r.shuffle(edges)
        A=adj(n,edges)
        if brooks(A) is not None:bcount+=1
        for j,c in enumerate(vizing(n,edges)):stats[j]+=c
        vcases+=1
    # Additional connected regular graphs including a 3-regular graph with a cut vertex.
    # Join two subdivided edges of K4 through a bridge; the former subdividers become degree 3.
    e=[(u,v) for u,v in combinations(range(4),2) if (u,v)!=(0,1)]+[(0,4),(1,4)]
    bridge=e+[(u+5,v+5) for u,v in e]+[(4,9)]
    assert brooks(adj(10,bridge)) is not None;bcount+=1
    # A two-vertex cut without a cut vertex: two copies of K4 with an edge removed;
    # join their degree-2 ends with two cross edges.
    pair=[(u,v) for u,v in combinations(range(4),2) if (u,v)!=(0,1)]
    twocut=pair+[(u+4,v+4) for u,v in pair]+[(0,4),(1,5)]
    assert brooks(adj(8,twocut)) is not None;bcount+=1
    assert min(stats)>0, stats
    for _ in range(250):
        a,b=r.randrange(1,6),r.randrange(1,6)
        edges=[(x,a+y) for x in range(a) for y in range(b) for _ in range(r.randrange(4))]
        r.shuffle(edges);konig(a+b,edges)
    A=adj(6,[(x,y) for x in range(3) for y in range(3,6)])
    assert vertex_colorable(A,2)
    lists=[{0,1},{0,2},{1,2}]*2
    assert not vertex_colorable(A,3,lists)
    for n in range(2,9):
        I=incident(n,list(combinations(range(n),2)))
        assert exact_edge(I,n if n%2 else n-1)
        if n%2:assert not exact_edge(I,n-1)
    print(f"Brooks constructive cases {bcount}; Vizing graphs {vcases}, fan branches {stats}, exhaustive class-I {edge_cases}; Konig multigraphs 250; list obstruction and complete edge coloring PASS")


if __name__=="__main__":
    audit()
