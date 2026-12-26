"""Independent finite models for GW45 condensation, DAGs, and tournaments."""
from itertools import product, permutations, combinations, combinations_with_replacement
from math import comb
from random import Random

def closure(n,edges):
    r=[[i==j or (i,j) in edges for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                r[i][j] |= r[i][k] and r[k][j]
    return r
def bfs(n,edges,start):
    q=[start];seen={start}
    for v in q:
        for i,j in edges:
            if i==v and j not in seen:
                seen.add(j);q.append(j)
    return seen

def condensation(n,edges,r):
    group={}
    for i in range(n):
        group[i]=min(j for j in range(n) if r[i][j] and r[j][i])
    groups=sorted(set(group.values()));idx={g:k for k,g in enumerate(groups)}
    ce={(idx[group[a]],idx[group[b]]) for a,b in edges if group[a]!=group[b]}
    return group,groups,idx,ce

def topological(n,edges):
    remaining=set(range(n));out=[]
    while remaining:
        source=next((v for v in sorted(remaining) if not any(a in remaining and b==v for a,b in edges)),None)
        if source is None:return None
        remaining.remove(source);out.append(source)
    return out

def test_dag_scc():
    graphs=cuts=acyclic=unique=reductions=0
    for n in range(5):
        types=[(i,j) for i in range(n) for j in range(n) if n<=3 or i!=j]
        for mask in range(1<<len(types)):
            edges={e for j,e in enumerate(types) if (mask>>j)&1}
            graphs+=1
            r=closure(n,edges)
            for i in range(n):assert bfs(n,edges,i)=={j for j in range(n) if r[i][j]}
            group,groups,idx,ce=condensation(n,edges,r)
            assert topological(len(groups),ce) is not None
            cr=closure(len(groups),ce)
            for i in range(n):
                assert bfs(n,{(a,b) for a,b in edges if group[a]==group[b]==group[i]},i)=={j for j in range(n) if group[j]==group[i]}
                for j in range(n):
                    assert cr[idx[group[i]]][idx[group[j]]]==r[i][j]
                    cuts+=1
            # Verify weak connectivity, using the original closure routine on symmetric edges.
            weak=closure(n,edges|{(b,a) for a,b in edges})
            cweak=closure(len(groups),ce|{(b,a) for a,b in ce})
            assert (bool(n) and all(weak[0]))==(bool(groups) and all(cweak[0]))
            # Independent permutation enumeration is an exact topological certificate.
            orders=[]
            for p in permutations(range(n)):
                pos={v:i for i,v in enumerate(p)}
                if all(pos[a]<pos[b] for a,b in edges):orders.append(p)
            alg=topological(n,edges)
            assert bool(orders)==(alg is not None)
            assert (not any(a==b for a,b in edges) and all(i==j or not (r[i][j] and r[j][i]) for i in range(n) for j in range(n)))==bool(orders)
            if not orders:continue
            acyclic+=1
            assert tuple(alg) in orders
            assert (len(orders)==1)==all((alg[i],alg[i+1]) in edges for i in range(n-1))
            unique+=len(orders)==1
            h={(a,b) for a in range(n) for b in range(n) if a!=b and r[a][b]
               and not any(k!=a and k!=b and r[a][k] and r[k][b] for k in range(n))}
            assert h<=edges and closure(n,h)==r
            for a,b in h:assert not closure(n,edges-{(a,b)})[a][b]
            reductions+=1
    print('PASS directed graphs/reachability pairs/DAG/unique/reductions',graphs,cuts,acyclic,unique,reductions)

def tournament(n,mask):
    return {(b,a) if mask>>i&1 else (a,b) for i,(a,b) in enumerate(combinations(range(n),2))}
def scores(n,e):
    return sorted(sum(a==i for a,b in e) for i in range(n))
def landau(s):
    return all(sum(s[:k])>=comb(k,2) for k in range(1,len(s))) and sum(s)==comb(len(s),2)

def redeem_path(n,edges):
    path=[]
    for x in range(n):
        j=next((j for j,v in enumerate(path) if (x,v) in edges),len(path))
        path.insert(j,x)
    assert sorted(path)==list(range(n)) and all((a,b) in edges for a,b in zip(path,path[1:]))
    return path

def constructive_cycle(n,e):
    # A maximal extension model uses the proof's local one/two vertex steps,
    # starting from any directed triangle (checked independently).
    C=next((list(p) for p in permutations(range(n),3)
            if all((p[j],p[(j+1)%3]) in e for j in range(3))),None)
    assert C is not None
    while len(C)<n:
        outside=set(range(n))-set(C);extended=False
        for x in outside:
            for i,v in enumerate(C):
                if (v,x) in e and (x,C[(i+1)%len(C)]) in e:
                    C.insert(i+1,x);extended=True;break
            if extended:break
        if extended:continue
        U={u for u in outside if all((c,u) in e for c in C)}
        W={w for w in outside if all((w,c) in e for c in C)}
        assert U and W and U|W==outside
        u,w=next((u,w) for u in U for w in W if (u,w) in e)
        C[1:1]=[u,w]
    assert sorted(C)==list(range(n)) and all((C[i],C[(i+1)%n]) in e for i in range(n))
    return C

def construct_scores(s):
    # Return labeled tournament for a sorted admissible integer score sequence.
    n=len(s);assert landau(s)
    if n==1:return set()
    original=s[:];steps=[]
    while True:
        k=next((k for k in range(1,n) if sum(s[:k])==comb(k,2)),None)
        if k is not None:break
        steps.append(s[:]);s=s[:];s[0]-=1;s[-1]+=1;assert landau(s)
    e=construct_scores(s[:k])|{(a+k,b+k) for a,b in construct_scores([x-k for x in s[k:]])}|{(i,j) for i in range(k,n) for j in range(k)}
    for old in reversed(steps):
        x,y=0,n-1
        if (y,x) in e:e.remove((y,x));e.add((x,y))
        else:
            assert (x,y) in e
            z=next(z for z in range(n) if (y,z) in e and (z,x) in e)
            e.remove((y,z));e.remove((z,x));e.add((z,y));e.add((x,z))
        assert [sum(a==i for a,b in e) for i in range(n)]==old
    assert [sum(a==i for a,b in e) for i in range(n)]==original
    assert len(e)==comb(n,2) and all(((i,j) in e)^((j,i) in e) for i,j in combinations(range(n),2))
    return e

def check_tournament(n,e,exact=False):
    r=closure(n,e);strong=all(all(row) for row in r)
    group,groups,idx,ce=condensation(n,e,r)
    order=topological(len(groups),ce)
    assert order is not None and len(ce)==comb(len(groups),2)
    order_idx={g:i for i,g in enumerate(order)}
    for u,v in e:
        if group[u]!=group[v]:assert order_idx[idx[group[u]]]<order_idx[idx[group[v]]]
    triangles=sum(all((p[j],p[(j+1)%3]) in e for j in range(3)) or
                  all((p[(j+1)%3],p[j]) in e for j in range(3))
                  for p in combinations(range(n),3))
    assert triangles==comb(n,3)-sum(comb(d,2) for d in scores(n,e))
    assert (triangles==0)==(topological(n,e) is not None)
    if n:redeem_path(n,e)
    if n>=3 and strong:constructive_cycle(n,e)
    if exact:
        actual=any(all((p[j],p[(j+1)%n]) in e for j in range(n)) for p in permutations(range(n))) if n>=3 else False
        assert actual==(strong and n>=3)
    assert landau(scores(n,e))

def test_tournaments():
    full=random=sequences=realized=0
    for n in range(1,6):
        actual=set()
        for mask in range(1<<comb(n,2)):
            e=tournament(n,mask)
            check_tournament(n,e,True);full+=1
            actual.add(tuple(scores(n,e)))
        for s in combinations_with_replacement(range(n),n):
            assert landau(s)==(s in actual);sequences+=1
    for n in range(1,8):
        for s in combinations_with_replacement(range(n),n):
            if landau(s):
                construct_scores(list(s));realized+=1
    rng=Random(45)
    for n in (6,7,8,9,10):
        for _ in range(100):
            e=tournament(n,rng.randrange(1<<comb(n,2)))
            check_tournament(n,e);random+=1
            construct_scores(scores(n,e))
    print('PASS tournaments exhaustive/random/score sequences compared/constructed',full,random,sequences,realized)
if __name__=='__main__':
    test_dag_scc();test_tournaments()
