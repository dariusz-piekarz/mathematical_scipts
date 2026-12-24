"""Finite models: graph persistence, interleaving, filtered Morse reduction, connection parity."""
from collections import defaultdict
from itertools import combinations
from random import Random
from math import atan, tan, exp, pi
from test_graph_and_knot_gw15 import simplices,codim1,arrows,topological,chain,face,rank

def barcode(vw,edges):
    parent=list(range(len(vw)))
    def root(i):
        while parent[i]!=i:
            i=parent[i]
        return i
    B0=[];B1=[]
    for a,b,w in sorted(edges,key=lambda e:e[2]):
        u,v=root(a),root(b)
        if u==v:
            B1.append((w,float('inf')));continue
        if (vw[v],v)<(vw[u],u):u,v=v,u
        if vw[v]<w:B0.append((vw[v],w))
        parent[v]=u
    B0 += [(vw[i],float('inf')) for i in range(len(vw)) if parent[i]==i]
    return B0,B1

def components(vw,edges,t):
    v=[i for i,w in enumerate(vw) if w<=t];parent={i:i for i in v}
    def root(i):
        while parent[i]!=i:i=parent[i]
        return i
    m=0
    for a,b,w in edges:
        if w<=t:
            assert a in parent and b in parent
            parent[root(a)]=root(b);m+=1
    return {i:root(i) for i in v},m

def direct_ranks(vw,edges,s,t):
    a,m=components(vw,edges,s);b,_=components(vw,edges,t)
    return len({b[i] for i in a}), m-len(a)+len(set(a.values()))

def count(B,s,t):return sum(a<=s and t<b for a,b in B)

def matching(B,C,eps):
    # Add diagonal copies to both sides; a perfect matching exists iff
    # a bottleneck matching of cost <= eps exists.
    n,m=len(B),len(C)
    def cost(a,b):
        if (a[1]==float('inf')) != (b[1]==float('inf')):return float('inf')
        return abs(a[0]-b[0]) if a[1]==float('inf') else max(abs(a[0]-b[0]),abs(a[1]-b[1]))
    adj=[]
    for a in B:
        adj.append([j for j,b in enumerate(C) if cost(a,b)<=eps]+list(range(m,m+n))*(a[1]-a[0]<=2*eps))
    for _ in C:
        adj.append([j for j,b in enumerate(C) if b[1]-b[0]<=2*eps]+list(range(m,m+n)))
    mt={}
    def augment(i,seen):
        for j in adj[i]:
            if j in seen:continue
            seen.add(j)
            if j not in mt or augment(mt[j],seen):mt[j]=i;return True
        return False
    return all(augment(i,set()) for i in range(n+m))

def test_graphs():
    rng=Random(5638);models=rankchecks=stability=bt=0
    for _ in range(160):
        n=rng.randrange(2,10);v=[rng.randrange(5) for i in range(n)]
        e=[]
        for _ in range(rng.randrange(1,17)):
            a,b=rng.randrange(n),rng.randrange(n);e.append((a,b,max(v[a],v[b])+rng.randrange(4)))
        B=barcode(v,e)
        d=[x+rng.randrange(-1,2) for x in v]
        e2=[(a,b,max(d[a],d[b],w+rng.randrange(-1,2))) for a,b,w in e]
        assert max([abs(x-y) for x,y in zip(v,d)]+[abs(x[2]-y[2]) for x,y in zip(e,e2)])<=1
        C=barcode(d,e2)
        for k in (0,1):assert matching(B[k],C[k],1);bt+=1
        for s in range(-1,8):
            for t in range(s,9):
                assert tuple(count(x,s,t) for x in B)==direct_ranks(v,e,s,t)
                rankchecks+=1
                if s+1<=t-1:
                    a=direct_ranks(v,e,s,t);b=direct_ranks(d,e2,s+1,t-1)
                    x=direct_ranks(d,e2,s,t);y=direct_ranks(v,e,s+1,t-1)
                    assert all(i<=j for i,j in zip(a,b)) and all(i<=j for i,j in zip(x,y))
                    stability+=1
        models+=1
    assert barcode([0,1,2],[(0,1,3),(1,2,4),(2,0,5)])==([(1,3),(2,4),(0,float('inf'))],[(5,float('inf'))])
    return models,rankchecks,stability,bt

def match_random(K,rng,w=None):
    cand=[(s,t) for t in sorted(K) for s in codim1(t) if w is None or w[s]==w[t]]
    rng.shuffle(cand);pairs=set();used=set()
    for a,b in cand:
        if a in used or b in used:continue
        if topological(K,arrows(K,pairs|{(a,b)})) is not None:
            pairs.add((a,b));used|={a,b}
    return pairs

def reduce(K,pairs,w=None):
    dims,D=chain(K)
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
            if w is not None:
                assert all(not c or w[s]<=w[t] for m in D.values() for (s,t),c in m.items())
    return dims,D

def nullspace_mod2_columns(A,n):
    # Rows of A encoded by bitsets, return nullspace basis as column bitsets.
    R=[sum((x%2)<<i for i,x in enumerate(row)) for row in A];piv=[];r=0
    for j in range(n):
        k=next((k for k in range(r,len(R)) if (R[k]>>j)&1),None)
        if k is None:continue
        R[r],R[k]=R[k],R[r]
        for k in range(len(R)):
            if k!=r and ((R[k]>>j)&1):R[k]^=R[r]
        piv.append(j);r+=1
    return [(1<<j)^sum((1<<p) for i,p in enumerate(piv) if (R[i]>>j)&1) for j in range(n) if j not in piv]

def bitrank(cols):
    piv={}
    for col in cols:
        while col:
            x=col.bit_length()-1
            if x not in piv:piv[x]=col;break
            col^=piv[x]
    return len(piv)

def rho(dims,D,w,k,s,t):
    src=[x for x in dims.get(k,[]) if w[x]<=s]
    dst=[x for x in dims.get(k,[]) if w[x]<=t]
    lower=[x for x in dims.get(k-1,[]) if w[x]<=s]
    upper=[x for x in dims.get(k+1,[]) if w[x]<=t]
    A=[[D.get(k,{}).get((y,x),0) for x in src] for y in lower]
    idx={x:i for i,x in enumerate(dst)}
    z=[sum((1<<idx[x]) for j,x in enumerate(src) if (a>>j)&1) for a in nullspace_mod2_columns(A,len(src))]
    b=[sum((D.get(k+1,{}).get((x,y),0)%2)<<idx[x] for x in dst) for y in upper]
    return bitrank(z+b)-bitrank(b)

def test_filtered():
    rng=Random(5639);models=checks=pairs=0
    for _ in range(130):
        n=rng.randrange(4,8);facets=[]
        for j in range(rng.randrange(4,9)):
            k=rng.randrange(2,min(n,4)+1);facets.append(face(*rng.sample(range(n),k)))
        K=simplices(facets)
        wv=[rng.randrange(4) for _ in range(n)]
        w={x:max(wv[i] for i in x) for x in K}
        ps=match_random(K,rng,w)
        orig=chain(K);red=reduce(K,ps,w)
        for k in range(len(orig[0])):
            for s in range(4):
                for t in range(s,4):
                    assert rho(*orig,w,k,s,t)==rho(*red,w,k,s,t)
                    checks+=1
        models+=1;pairs+=len(ps)
    return models,checks,pairs

def torus(n):
    v=lambda i,j:(i%n)*n+j%n
    return simplices({f for i in range(n) for j in range(n) for f in (face(v(i,j),v(i+1,j),v(i,j+1)),face(v(i+1,j),v(i+1,j+1),v(i,j+1)))})
def test_connections():
    rng=Random(5640);models=checks=0
    for K in [simplices(list(combinations(range(4),3))),torus(3),torus(4)]:
        inc=defaultdict(list)
        for t in K:
            if len(t)==3:
                for a in codim1(t):inc[a].append(t)
        assert all(len(ts)==2 for ts in inc.values())
        for _ in range(25):
            pairs=match_random(K,rng)
            low={a:b for a,b in pairs};high={b:a for a,b in pairs}
            dims,D=reduce(K,pairs)
            def down(x):
                seen=set()
                while x in low:
                    assert x not in seen;seen.add(x)
                    x,=set((v,) for v in low[x])-{x}
                return x
            def up(x):
                seen=set()
                while x in high:
                    assert x not in seen;seen.add(x)
                    x,=set(inc[high[x]])-{x}
                return x
            for a in dims[1]:
                vlist=[down((x,)) for x in a];tlist=[up(t) for t in inc[a]]
                for v in dims[0]:
                    assert D[1].get((v,a),0)%2==vlist.count(v)%2;checks+=1
                for t in dims[2]:
                    assert D[2].get((a,t),0)%2==tlist.count(t)%2;checks+=1
            models+=1
    return models,checks

if __name__=="__main__":
    print("GW56 filtered graphs, rank comparisons, interleaving rank bounds, bottleneck matches:",test_graphs())
    print("GW56 filtered Morse complexes, persistent-rank comparisons mod 2, equal-grade pairs:",test_filtered())
    print("GW56 sphere/torus matchings, incidence parity checks:",test_connections())
