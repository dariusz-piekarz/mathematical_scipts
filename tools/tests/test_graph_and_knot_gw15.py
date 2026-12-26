"""Finite models for GW15: annulus collapses and acyclic signed chain eliminations."""
from collections import defaultdict, Counter, deque
from itertools import combinations
from fractions import Fraction
from random import Random

def face(*s): return tuple(sorted(s))
def simplices(facets):
    return {f for t in facets for k in range(1,len(t)+1) for f in combinations(t,k)}

def codim1(t):
    if len(t)==1:return []
    return [t[:i]+t[i+1:] for i in range(len(t))]

def arrows(K,pairs):
    return [(t,s) if (s,t) in pairs else (s,t) for t in K for s in codim1(t)]

def topological(vertices,edges):
    adj={v:[] for v in vertices}; degree={v:0 for v in vertices}
    for u,v in edges:adj[u].append(v);degree[v]+=1
    Q=deque(sorted(v for v in vertices if degree[v]==0));order=[]
    while Q:
        u=Q.popleft();order.append(u)
        for v in adj[u]:
            degree[v]-=1
            if degree[v]==0:Q.append(v)
    return order if len(order)==len(vertices) else None

def rank(A,mod=0):
    if not A or not A[0]:return 0
    M=[[v%mod if mod else Fraction(v) for v in row] for row in A]
    r=0
    for j in range(len(M[0])):
        k=next((k for k in range(r,len(M)) if M[k][j]),None)
        if k is None:continue
        M[r],M[k]=M[k],M[r]
        pivot=M[r][j]
        M[r]=[(v*pow(pivot,-1,mod))%mod if mod else v/pivot for v in M[r]]
        for k in range(r+1,len(M)):
            a=M[k][j]
            if not a:continue
            M[k]=[(x-a*y)%mod if mod else x-a*y for x,y in zip(M[k],M[r])]
        r+=1
        if r==len(M):break
    return r

def chain(K):
    dims={p:sorted(s for s in K if len(s)==p+1) for p in range(max(map(len,K)))}
    D={}
    for p in range(1,len(dims)):
        D[p]={(s,t):(-1)**i for t in dims[p] for i,s in enumerate(codim1(t))}
    return dims,D

def betti(dims,D,mod):
    ranks={p:rank([[D[p].get((s,t),0) for t in dims[p]] for s in dims[p-1]],mod) for p in range(1,len(dims))}
    return [len(dims[p])-ranks.get(p,0)-ranks.get(p+1,0) for p in dims]

def check_square(dims,D):
    for p in range(2,len(dims)):
        for t in dims[p]:
            for s in dims[p-2]:
                assert sum(D[p-1].get((s,x),0)*D[p].get((x,t),0) for x in dims[p-1])==0

def reduce(K,pairs):
    dims,D=chain(K); before=[betti(dims,D,b) for b in (0,2,3)]
    order=topological(K,arrows(K,pairs));assert order is not None
    potential={x:i for i,x in enumerate(order)}
    # All V-steps strictly decrease the potential.
    steps=0
    for a,b in pairs:
        assert potential[a]>potential[b]
        for x in codim1(b):
            if x!=a:
                assert potential[b]>potential[x];steps+=1
    pivots=0
    for p in range(len(dims)-1):
        ps=[(a,b) for a,b in pairs if len(a)==p+1]
        idx=list(range(len(ps)))
        rel=[(j,i) for i,(a,_) in enumerate(ps) for j,(_,b) in enumerate(ps) if i!=j and a in codim1(b)]
        seq=topological(idx,rel);assert seq is not None
        for k in seq:
            a,b=ps[k];lam=D[p+1].get((a,b),0);assert abs(lam)==1
            rows=[s for s in dims[p] if s!=a]; cols=[t for t in dims[p+1] if t!=b]
            D[p+1]={(s,t):D[p+1].get((s,t),0)-D[p+1].get((s,b),0)*lam*D[p+1].get((a,t),0) for s in rows for t in cols}
            dims[p]=rows;dims[p+1]=cols
            if p>0:D[p]={k:v for k,v in D[p].items() if k[1]!=a}
            if p+2<len(dims):D[p+2]={k:v for k,v in D[p+2].items() if k[0]!=b}
            check_square(dims,D);pivots+=1
    assert [betti(dims,D,b) for b in (0,2,3)]==before
    used={x for pair in pairs for x in pair}
    assert set(x for d in dims.values() for x in d)==K-used
    return pivots,steps,before

def annulus(n):
    a=lambda i:i%n
    b=lambda i:n+i%n
    A=[face(a(i),a(i+1),b(i+1)) for i in range(n)]
    B=[face(a(i),b(i),b(i+1)) for i in range(n)]
    K=simplices(A+B);rest=K.copy()
    ps=[(face(a(i),a(i+1)),A[i]) for i in range(n)]+[(face(a(i),b(i+1)),B[i]) for i in range(n)]+[((a(i),),face(a(i),b(i))) for i in range(n)]
    for s,t in ps:
        assert {u for u in rest if set(s)<set(u)}=={t}
        rest.remove(s);rest.remove(t)
        assert all(f in rest for u in rest for f in codim1(u))
    assert rest==simplices([face(b(i),b(i+1)) for i in range(n)])
    ps.extend(((b(i),),face(b(i-1),b(i))) for i in range(1,n))
    assert Counter(map(len,K))=={1:2*n,2:4*n,3:2*n}
    a1,a2,bet=reduce(K,set(ps))
    assert bet==[[1,1,0]]*3
    return a1,a2

def random_matching(K,rng):
    cand=[(s,t) for t in sorted(K) for s in codim1(t)]
    rng.shuffle(cand);pairs=set();used=set()
    for s,t in cand:
        if s in used or t in used or rng.random()<.2:continue
        test=pairs|{(s,t)}
        if topological(K,arrows(K,test)) is not None:
            pairs=test;used|={s,t}
    return pairs

def test():
    rng=Random(1539);models=steps=pivots=0
    for n in range(3,14):
        p,s=annulus(n);pivots+=p;steps+=s;models+=1
    for _ in range(230):
        n=rng.randrange(4,8)
        facets=[]
        for _ in range(3+rng.randrange(8)):
            k=rng.randrange(2,min(4,n)+1)
            facets.append(face(*rng.sample(range(n),k)))
        K=simplices(facets);pairs=random_matching(K,rng)
        p,s,_=reduce(K,pairs);pivots+=p;steps+=s;models+=1
    return models,pivots,steps
if __name__=="__main__":
    print("GW15 annuli and random complexes, signed pivots, decreasing V-steps:",test())
