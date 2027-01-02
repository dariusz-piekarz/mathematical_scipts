"""Finite models for Tutte-Berge, Hopcroft-Karp, and recursive Edmonds search."""
from itertools import combinations
from functools import lru_cache
from collections import deque
from random import Random

def oracle(V,E):
    V=sorted(V);idx={v:i for i,v in enumerate(V)}
    adj=[0]*len(V)
    for u,v in E.values():
        adj[idx[u]]|=1<<idx[v];adj[idx[v]]|=1<<idx[u]
    @lru_cache(None)
    def f(mask):
        if not mask:return 0
        low=mask&-mask;i=low.bit_length()-1;rest=mask^low
        best=f(rest);choices=adj[i]&rest
        while choices:
            bit=choices&-choices;choices^=bit;best=max(best,1+f(rest^bit))
        return best
    return f((1<<len(V))-1)

def odd_components(V,E):
    unseen=set(V);q=0
    while unseen:
        u=next(iter(unseen));unseen.remove(u);group=[u]
        for x in group:
            for a,b in E.values():
                y=b if a==x else a if b==x else None
                if y in unseen:unseen.remove(y);group.append(y)
        q+=len(group)%2
    return q

def mate_map(V,E,M):
    mate={}
    for i in M:
        a,b=E[i]
        assert a in V and b in V and a!=b and a not in mate and b not in mate
        mate[a]=(b,i);mate[b]=(a,i)
    return mate

def check_augment(V,E,M,P):
    verts,ids=P
    mate=mate_map(V,E,M)
    assert len(verts)==len(ids)+1 and len(ids)%2==1 and len(verts)==len(set(verts))
    assert verts[0] not in mate and verts[-1] not in mate
    for j,i in enumerate(ids):
        assert set(E[i])=={verts[j],verts[j+1]} and (i in M)==bool(j%2)
    assert len(M^set(ids))==len(M)+1
    mate_map(V,E,M^set(ids))
    return M^set(ids)

stats={'contractions':0,'nested':0,'lifts':0,'free_base':0,'matched_base':0}

def aug(V,E,M,depth=0):
    """Literal recursive forest/contraction model with explicit edge identities."""
    mate=mate_map(V,E,M);out={v:[] for v in V}
    for i,(u,v) in E.items():out[u].append((v,i));out[v].append((u,i))
    parent={v:(None,None) for v in V if v not in mate}
    root={v:v for v in parent};level={v:0 for v in parent};q=deque(sorted(parent))
    def path(v):
        vs=[v];es=[]
        while parent[v][0] is not None:
            v,e=parent[v];vs.append(v);es.append(e)
        return vs[::-1],es[::-1]
    while q:
        x=q.popleft()
        for y,i in out[x]:
            if i in M:continue
            if y not in parent:
                assert y in mate
                z,j=mate[y];assert z not in parent
                parent[y]=(x,i);parent[z]=(y,j)
                root[y]=root[z]=root[x];level[y]=level[x]+1;level[z]=level[x]+2
                q.append(z);continue
            if level[y]%2:continue
            X,xe=path(x);Y,ye=path(y)
            if root[x]!=root[y]:
                return (X+Y[::-1],xe+[i]+ye[::-1])
            k=0
            while k+1<min(len(X),len(Y)) and X[k+1]==Y[k+1]:k+=1
            base=X[k];assert level[base]%2==0
            # cyclic vertex sequence and circular edge IDs (no closing repeated vertex).
            cv=X[k:]+Y[k+1:][::-1]
            ce=xe[k:]+[i]+ye[k:][::-1]
            assert len(cv)==len(ce) and len(cv)%2 and len(cv)>=3
            assert len(set(cv))==len(cv)
            for j,e in enumerate(ce):
                assert set(E[e])=={cv[j],cv[(j+1)%len(cv)]} and (e in M)==bool(j%2)
            C=set(cv);beta=max(V)+1
            V2=(V-C)|{beta};E2={}
            for e,(u,v) in E.items():
                if u in C and v in C:continue
                E2[e]=(beta if u in C else u,beta if v in C else v)
            M2=M&set(E2)
            assert len(M)-len(M2)==(len(C)-1)//2
            # Independent brute-force verification of the existence equivalence.
            assert (len(M)<oracle(V,E))==(len(M2)<oracle(V2,E2))
            stats['contractions']+=1
            if depth:stats['nested']+=1
            stats['matched_base' if base in mate else 'free_base']+=1
            Q=aug(V2,E2,M2,depth+1)
            if Q is None:return None
            check_augment(V2,E2,M2,Q)
            vs,es=Q
            if beta not in vs:return Q
            stats['lifts']+=1
            pos=vs.index(beta)
            # orient so the free beta starts Q or the matched edge enters beta.
            if pos==len(vs)-1 or (0<pos<len(vs)-1 and es[pos-1] not in M2):
                vs=vs[::-1];es=es[::-1];pos=vs.index(beta)
            assert pos==0 or es[pos-1] in M2
            e=es[pos];xx=next(v for v in E[e] if v in C)
            j=cv.index(xx)
            if j%2==0:inner_v=cv[:j+1];inner_e=ce[:j]
            else:inner_v=[base]+cv[j:][::-1];inner_e=ce[j:][::-1]
            assert len(inner_e)%2==0
            R=(vs[:pos]+inner_v+vs[pos+1:],es[:pos]+inner_e+es[pos:])
            check_augment(V,E,M,R)
            return R
    return None

def edmonds(V,E,M=None):
    M=set() if M is None else set(M)
    while True:
        P=aug(V,E,M)
        if P is None:break
        M=check_augment(V,E,M,P)
    assert len(M)==oracle(V,E)
    return M

def graph(n,mask):
    return {i:e for i,e in enumerate(combinations(range(n),2)) if mask>>i&1}

def test_general():
    graphs=deficiencies=starts=0
    for n in range(6):
        V=set(range(n))
        for mask in range(1<<(n*(n-1)//2)):
            E=graph(n,mask);want=oracle(V,E)
            d=max(odd_components(V-{j for j in V if s>>j&1},E)-s.bit_count() for s in range(1<<n))
            assert d==n-2*want;deficiencies+=1
            edmonds(V,E);graphs+=1
            if n<=4:
                ids=list(E)
                for k in range(1<<len(ids)):
                    M={e for j,e in enumerate(ids) if k>>j&1}
                    endpoints=[v for e in M for v in E[e]]
                    if len(endpoints)==len(set(endpoints)):
                        P=aug(V,E,M)
                        assert (P is not None)==(len(M)<want)
                        if P is not None:check_augment(V,E,M,P)
                        starts+=1
    rng=Random(460)
    for n in (6,7,8,9,10):
        for _ in range(100):
            V=set(range(n));p=rng.uniform(.10,.9);E={i:e for i,e in enumerate(combinations(range(n),2)) if rng.random()<p}
            # some original parallel edges as well.
            for e in list(E.values()):
                if rng.random()<.08:E[max(E,default=-1)+1]=e
            ids=list(E);rng.shuffle(ids);M=set();occupied=set()
            for i in ids:
                u,v=E[i]
                if u not in occupied and v not in occupied and rng.random()<.7:M.add(i);occupied|={u,v}
            edmonds(V,E,M);graphs+=1
            if n<=8:
                d=max(odd_components(V-{j for j in V if s>>j&1},E)-s.bit_count() for s in range(1<<n))
                assert d==n-2*oracle(V,E);deficiencies+=1
    assert min(stats.values())>0,stats
    # Counterexample: contracting the odd cycle without a stem is invalid.
    V=set(range(6));E={0:(0,1),1:(1,2),2:(2,0),3:(0,3),4:(1,4),5:(2,5)}
    M={1,3};assert oracle(V,E)==3 and aug(V,E,M) is not None
    V2={3,4,5,6};E2={3:(6,3),4:(6,4),5:(6,5)}
    assert oracle(V2,E2)==1 and aug(V2,E2,{3}) is None
    print('PASS general graphs/Tutte-Berge/all starting matchings',graphs,deficiencies,starts,stats)

def hk(a,b,E):
    A=set(range(a));B=set(range(a,a+b));V=A|B
    M=set();last=0;phases=0
    while True:
        mate=mate_map(V,E,M);out={v:[] for v in V}
        for i,(u,v) in E.items():
            assert u in A and v in B
            if i in M:out[v].append((u,i))
            else:out[u].append((v,i))
        sources=sorted(A-set(mate));targets=B-set(mate)
        d={u:0 for u in sources};q=deque(sources)
        while q:
            u=q.popleft()
            for v,_ in out[u]:
                if v not in d:d[v]=d[u]+1;q.append(v)
        ell=min((d[v] for v in targets if v in d),default=None)
        if ell is None:break
        assert ell>last;last=ell;phases+=1
        used=set();dead=set();ptr={v:0 for v in V}
        def dfs(u):
            if u in used or u in dead:return None
            if u in targets and d[u]==ell:return ([u],[])
            while ptr[u]<len(out[u]):
                v,i=out[u][ptr[u]];ptr[u]+=1
                if d.get(v)!=d[u]+1 or d[v]>ell:continue
                path=dfs(v)
                if path:return ([u]+path[0],[i]+path[1])
            dead.add(u);return None
        found=[]
        for u in sources:
            R=dfs(u)
            if R:
                check_augment(V,E,M,R)
                assert len(R[1])==ell and not used.intersection(R[0])
                used.update(R[0]);found.extend(R[1])
        assert found
        M^=set(found)
        mate_map(V,E,M)
    assert len(M)==oracle(V,E)
    return phases

def test_bipartite():
    graphs=phases=0
    for a,b in ((0,0),(0,3),(1,3),(2,3),(3,3),(3,4)):
        types=[(u,v) for u in range(a) for v in range(a,a+b)]
        for mask in range(1<<len(types)):
            E={i:e for i,e in enumerate(types) if mask>>i&1}
            phases+=hk(a,b,E);graphs+=1
    rng=Random(461)
    for a,b in ((4,4),(5,5),(5,6)):
        types=[(u,v) for u in range(a) for v in range(a,a+b)]
        for _ in range(100):
            p=rng.uniform(.1,.9);E={i:e for i,e in enumerate(types) if rng.random()<p}
            phases+=hk(a,b,E);graphs+=1
    print('PASS bipartite graphs / phases',graphs,phases)
if __name__=='__main__':
    test_general();test_bipartite()
