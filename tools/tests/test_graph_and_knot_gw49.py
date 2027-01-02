"""Finite models for reductions, weighted cover, TSP and Steiner approximation."""
from itertools import product, combinations, permutations
from random import Random
from math import inf
from functools import lru_cache

def satisfiable(n, clauses):
    return any(all(any(bool(mask>>(abs(x)-1)&1)==(x>0) for x in c)
                   for c in clauses) for mask in range(1<<n))
def nae_sat(n,clauses):
    return any(all(len({bool(mask>>(abs(x)-1)&1)==(x>0) for x in c})==2
                   for c in clauses) for mask in range(1<<n))
def clique_reduction(clauses):
    literals=[(i,x) for i,c in enumerate(clauses) for x in c]
    edges={(j,k) for j,k in combinations(range(len(literals)),2)
           if literals[j][0]!=literals[k][0] and literals[j][1]!=-literals[k][1]}
    return len(literals),edges
def has_clique(n,e,k):
    return any(all((u,v) in e for u,v in combinations(c,2)) for c in combinations(range(n),k))
def color_graph(n,clauses):
    # T,F,B = 0,1,2. literal vertices are indexed separately.
    N=3+2*n+3*len(clauses);edges={(0,1),(0,2),(1,2)}
    for i in range(n):
        a,b=3+2*i,4+2*i
        edges|={(a,b),(2,a),(2,b)}
    def lit(x):return 3+2*(abs(x)-1)+(x<0)
    for i,c in enumerate(clauses):
        start=3+2*n+3*i;q=list(range(start,start+3))
        edges.update(combinations(q,2))
        edges.update(tuple(sorted((a,lit(x)))) for a,x in zip(q,c))
    adj=[set() for _ in range(N)]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    return adj
def three_colorable(adj):
    n=len(adj);col=[-1]*n;col[:3]=[0,1,2]
    def dfs():
        if all(x>=0 for x in col):return True
        options=[]
        for i in range(n):
            if col[i]<0:
                allowed={0,1,2}-{col[j] for j in adj[i]}
                if not allowed:return False
                options.append((len(allowed),-len(adj[i]),i,allowed))
        _,_,i,allowed=min(options)
        for k in allowed:
            col[i]=k
            if dfs():return True
        col[i]=-1;return False
    return dfs()

def ham(n,arcs):
    adj=[[] for _ in range(n)]
    for a,b in arcs:adj[a].append(b)
    @lru_cache(None)
    def dfs(v,mask):
        if mask==(1<<n)-1:return 0 in adj[v]
        return any(not mask>>w&1 and dfs(w,mask|1<<w) for w in adj[v])
    return dfs(0,1)
def split(n,arcs):
    edges={(3*v,3*v+1) for v in range(n)}|{(3*v+1,3*v+2) for v in range(n)}
    edges|={(3*u+2,3*v) for u,v in arcs}
    return edges|{(v,u) for u,v in edges}

def cover(n,edges,w):
    C={i for i in range(n) if w[i]==0};slack=list(w)
    dual=[0]*len(edges)
    while True:
        j=next((j for j,(u,v) in enumerate(edges) if u not in C and v not in C),None)
        if j is None:break
        u,v=edges[j];d=min(slack[u],slack[v]);assert d>0
        dual[j]+=d;slack[u]-=d;slack[v]-=d
        C.update(i for i in (u,v) if slack[i]==0)
    A=sum(w[i] for i in C)
    opt=min(sum(w[i] for i in range(n) if mask>>i&1)
            for mask in range(1<<n) if all(mask>>u&1 or mask>>v&1 for u,v in edges))
    assert all(u in C or v in C for u,v in edges)
    assert sum(dual)<=opt and A<=2*opt
    return opt

def mst(vertices,edges):
    vertices=set(vertices)
    if len(vertices)<=1:return 0,[]
    parent={v:v for v in vertices}
    def find(v):
        while parent[v]!=v:v=parent[v]
        return v
    out=[]
    for a,b,w in sorted(edges,key=lambda e:e[2]):
        if a in vertices and b in vertices and find(a)!=find(b):
            parent[find(a)]=find(b);out.append((a,b,w))
    if len(out)!=len(vertices)-1:return inf,[]
    return sum(e[2] for e in out),out
def distances(n,edges):
    d=[[inf]*n for _ in range(n)];nxt=[[None]*n for _ in range(n)]
    for i in range(n):d[i][i]=0
    for a,b,w in edges:
        if w<d[a][b]:d[a][b]=d[b][a]=w;nxt[a][b]=b;nxt[b][a]=a
    for k,i,j in product(range(n),repeat=3):
        if d[i][j]>d[i][k]+d[k][j]:
            d[i][j]=d[i][k]+d[k][j];nxt[i][j]=nxt[i][k]
    return d,nxt
def steiner_exact(n,edges,R):
    return min(mst([v for v in range(n) if mask>>v&1],edges)[0]
               for mask in range(1<<n) if all(mask>>v&1 for v in R))
def steiner_approx(n,edges,R):
    d,nxt=distances(n,edges)
    _,tree=mst(R,[(u,v,d[u][v]) for u,v in combinations(sorted(R),2)])
    used=set()
    for u,v,w in tree:
        assert w<inf
        while u!=v:
            a=nxt[u][v];assert a is not None
            used.add(tuple(sorted((u,a))));u=a
    original={(min(a,b),max(a,b)):w for a,b,w in edges}
    U=set(R)|{v for e in used for v in e}
    val,_=mst(U,[(a,b,original[a,b]) for a,b in used])
    return val
def tsp_brute(d):
    n=len(d)
    return min(sum(d[a][b] for a,b in zip((0,)+p,p+(0,))) for p in permutations(range(1,n)))
def tsp_dp(d):
    n=len(d)
    @lru_cache(None)
    def f(mask,j):
        if mask==1 and j==0:return 0
        if j==0:return inf
        return min(f(mask^(1<<j),i)+d[i][j] for i in range(n) if i!=j and mask>>i&1)
    return min(f((1<<n)-1,j)+d[j][0] for j in range(1,n))
def tsp_double(d):
    n=len(d);_,tree=mst(range(n),[(u,v,d[u][v]) for u,v in combinations(range(n),2)])
    adj=[[] for _ in range(n)]
    for u,v,w in tree:adj[u].append(v);adj[v].append(u)
    order=[]
    def visit(v,p):
        order.append(v)
        for u in adj[v]:
            if u!=p:visit(u,v)
    visit(0,-1)
    return sum(d[u][v] for u,v in zip(order,order[1:]+order[:1]))

if __name__=="__main__":
    rng=Random(4901);logic=ham_cases=graph_cases=stein_cases=tsp_cases=0
    for _ in range(550):
        n=rng.randrange(1,5);m=rng.randrange(1,6)
        clauses=[tuple(rng.choice(tuple(range(1,n+1))+tuple(range(-n,0))) for j in range(3)) for i in range(m)]
        truth=satisfiable(n,clauses)
        k,e=clique_reduction(clauses)
        assert has_clique(k,e,m)==truth
        z=n+1;nae=[]
        for i,(a,b,c) in enumerate(clauses):
            y=n+2+i;nae.extend(((a,b,y),(-y,c,z)))
        assert nae_sat(n+m+1,nae)==truth
        assert three_colorable(color_graph(n+m+1,nae))==truth
        logic+=1
    for n in range(2,5):
        possible=[(i,j) for i in range(n) for j in range(n) if i!=j]
        masks=range(1<<len(possible)) if n<=3 else [rng.randrange(1<<len(possible)) for _ in range(200)]
        for mask in masks:
            arcs={e for j,e in enumerate(possible) if mask>>j&1}
            assert ham(n,arcs)==ham(3*n,split(n,arcs))
            ham_cases+=1
    for n in range(1,9):
        for _ in range(100):
            e=[(u,v) for u,v in combinations(range(n),2) if rng.random()<.30]
            cover(n,e,[rng.randrange(0,11) for _ in range(n)])
            k=cover(n,e,[1]*n)
            all_pairs=set(combinations(range(n),2));comp=all_pairs-set(e)
            ind=max(len(S) for m in range(1<<n) for S in [[i for i in range(n) if m>>i&1]]
                    if all((a,b) not in set(e) for a,b in combinations(S,2)))
            assert k==n-ind and has_clique(n,comp,ind)
            graph_cases+=1
            if n<=5:
                # vertex cover -> unit-cost Steiner; root n, then edge terminals
                arcs=[(n,v,1) for v in range(n)]+[(v,n+1+i,1) for i,edge in enumerate(e) for v in edge]
                R={n}|set(range(n+1,n+1+len(e)))
                assert steiner_exact(n+1+len(e),arcs,R)==len(e)+k
                stein_cases+=1
    for n in range(3,8):
        for _ in range(70):
            # connected weighted sparse graph, possibly zero edges, metric closure
            edges=[(i,j,rng.randrange(0,10)) for i,j in combinations(range(n),2)
                   if j==i+1 or rng.random()<.28]
            d,_=distances(n,edges)
            opt=tsp_brute(d); assert tsp_dp(d)==opt
            assert tsp_double(d)<=2*opt
            R={v for v in range(n) if rng.random()<.55} or {0}
            assert steiner_approx(n,edges,R)<=2*steiner_exact(n,edges,R)
            stein_cases+=1;tsp_cases+=1
            # 1/2 metric construction checks the Hamilton threshold.
            original={(u,v) for u,v,w in edges};arcs=original|{(v,u) for u,v in original}
            M=[[0 if i==j else 1 if (min(i,j),max(i,j)) in original else 2 for j in range(n)] for i in range(n)]
            assert (tsp_dp(M)==n)==ham(n,arcs)
            gap=3*n+1
            general=[[0 if i==j else 1 if (min(i,j),max(i,j)) in original else gap for j in range(n)] for i in range(n)]
            exact=tsp_dp(general)
            assert (exact<gap)==ham(n,arcs)
    print(f"PASS SAT/NAE/clique/3-colour reductions: {logic}")
    print(f"PASS directed to undirected Hamilton: {ham_cases}")
    print(f"PASS cover/independence and weighted 2-approx: {graph_cases}")
    print(f"PASS Steiner reduction/approximation: {stein_cases}")
    print(f"PASS TSP exact/2-approx/Hamilton gap: {tsp_cases}")
