"""Small exact independent checks of the code and degree formula."""
import itertools,random,collections
rng=random.Random(2026122402)
def encode(n,edges):
    adj={i:set() for i in range(1,n+1)}
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    out=[]
    while len(adj)>2:
        u=min(x for x,ns in adj.items() if len(ns)==1)
        v=next(iter(adj[u]));out.append(v)
        adj[v].remove(u);del adj[u]
    return tuple(out)
def decode(n,code):
    active=set(range(1,n+1));cnt=collections.Counter(code);e=[]
    for v in code:
        u=min(x for x in active if cnt[x]==0)
        assert v in active and v!=u
        e.append((min(u,v),max(u,v)));active.remove(u);cnt[v]-=1
    e.append(tuple(sorted(active)))
    return tuple(sorted(e))
def independent(n,code):
    edges=decode(n,code)
    assert len(edges)==n-1 and len(set(edges))==n-1
    # connectivity via disjoint sets, no cycle
    p=list(range(n+1))
    def root(x):
        while p[x]!=x:x=p[x]
        return x
    degree=collections.Counter()
    for a,b in edges:
        assert root(a)!=root(b)
        p[root(a)]=root(b);degree[a]+=1;degree[b]+=1
    assert len({root(x) for x in range(1,n+1)})==1
    assert encode(n,edges)==tuple(code)
    assert all(degree[x]==1+code.count(x) for x in range(1,n+1))
    return edges
count=0
for n in range(2,6):
    seen=set()
    for code in itertools.product(range(1,n+1),repeat=n-2):
        e=independent(n,code);assert e not in seen;seen.add(e);count+=1
    assert len(seen)==n**(n-2)
for _ in range(250):
    n=rng.randrange(6,30);code=tuple(rng.randrange(1,n+1) for _ in range(n-2))
    independent(n,code);count+=1
print('PASS',count,'independent Prüfer inverse, acyclicity, degree checks')
