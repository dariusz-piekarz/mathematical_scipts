"""Independent finite graph models for the new GW-01 operations and symmetries."""
from itertools import combinations, permutations
from collections import deque
from random import Random

def all_graphs(n):
    edges=list(combinations(range(n),2))
    for mask in range(1<<len(edges)):
        yield n, {edges[i] for i in range(len(edges)) if (mask>>i)&1}

def degrees(n,E):
    return [sum(v in e for e in E) for v in range(n)]

def complement(n,E):
    return set(combinations(range(n),2))-E

def adj(E,a,b):
    return a!=b and tuple(sorted((a,b))) in E

def distances(n,E):
    mat=[]
    for s in range(n):
        d=[float("inf")]*n;d[s]=0;q=deque([s])
        while q:
            v=q.popleft()
            for u in range(n):
                if adj(E,u,v) and d[u]==float("inf"):
                    d[u]=d[v]+1;q.append(u)
        mat.append(d)
    return mat

def products(G,H):
    n,E=G;p,F=H
    N=degrees(n,E);M=degrees(p,F)
    # Construct by a scan of all unordered pairs rather than by multiplying degrees.
    vertices=[(u,x) for u in range(n) for x in range(p)]
    car=set();direct=set()
    for i,j in combinations(range(n*p),2):
        u,x=vertices[i];v,y=vertices[j]
        if (u==v and adj(F,x,y)) or (x==y and adj(E,u,v)):
            car.add((i,j))
        if adj(E,u,v) and adj(F,x,y):
            direct.add((i,j))
    strong=car|direct
    assert not car&direct
    assert [len(car),len(direct),len(strong)]==[len(E)*p+n*len(F),2*len(E)*len(F),len(E)*p+n*len(F)+2*len(E)*len(F)]
    assert degrees(n*p,car)==[N[u]+M[x] for u,x in vertices]
    assert degrees(n*p,direct)==[N[u]*M[x] for u,x in vertices]
    assert degrees(n*p,strong)==[N[u]+M[x]+N[u]*M[x] for u,x in vertices]
    first=distances(n,E);second=distances(p,F);actual=distances(n*p,car)
    for i,(u,x) in enumerate(vertices):
        for j,(v,y) in enumerate(vertices):
            assert actual[i][j]==first[u][v]+second[x][y]
    # disjoint union/join and De Morgan, explicit cross-pair count
    copy={(u+n,v+n) for u,v in F};cross={(u,v+n) for u in range(n) for v in range(p)}
    union=E|copy;join=union|cross
    assert len(union)==len(E)+len(F) and len(join)==len(E)+len(F)+n*p
    assert degrees(n+p,union)==N+M
    assert degrees(n+p,join)==[v+p for v in N]+[v+n for v in M]
    cu=complement(n,E)|{(u+n,v+n) for u,v in complement(p,F)}
    assert complement(n+p,union)==cu|cross and complement(n+p,join)==cu
    # line graph as edge pair enumeration
    for vnum,edges in (G,H):
        el=sorted(edges);d=degrees(vnum,edges)
        L={(i,j) for i,j in combinations(range(len(el)),2) if set(el[i])&set(el[j])}
        assert len(L)==sum(k*(k-1)//2 for k in d)
        assert degrees(len(el),L)==[d[u]+d[v]-2 for u,v in el]

def auto_and_matrix(n,E):
    autos=[]
    for perm in permutations(range(n)):
        image={tuple(sorted((perm[u],perm[v]))) for u,v in E}
        h= image <= E
        a=all(adj(E,u,v)==adj(E,perm[u],perm[v]) for u,v in combinations(range(n),2))
        assert h==a
        if a:autos.append(perm)
    return autos

rng=Random(20261224)
small=[G for n in range(4) for G in all_graphs(n)]
pairs=0
for G in small:
    for H in small:
        products(G,H);pairs+=1
for _ in range(600):
    n=rng.randrange(6);p=rng.randrange(6)
    E={e for e in combinations(range(n),2) if rng.random()<.45}
    F={e for e in combinations(range(p),2) if rng.random()<.45}
    products((n,E),(p,F));pairs+=1
perm_count=0
for n in range(2,7):
    path={(i,i+1) for i in range(n-1)}
    assert len(auto_and_matrix(n,path))==2
    from math import factorial
    perm_count+=factorial(n)
    if n>=3:
        cyc=path|{(0,n-1)}
        assert len(auto_and_matrix(n,cyc))==2*n
        perm_count+=factorial(n)
for n in range(1,6):
    from math import factorial
    assert len(auto_and_matrix(n,set(combinations(range(n),2))))==factorial(n)
    perm_count+=factorial(n)
print(f"PASS {pairs} independent graph-pair checks; {perm_count} permutation checks")
