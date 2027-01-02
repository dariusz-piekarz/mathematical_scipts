"""Finite models: treewidth by elimination vs chordal completions, DP vs brute force."""
from itertools import combinations,product,permutations
from functools import lru_cache
from random import Random
from test_graph_and_knot_gw52 import make_graph, peo, clique, all_sets


@lru_cache(None)
def width(n, edges):
    if n==0:return -1
    A=make_graph(n,edges)
    res=n-1
    for v in range(n):
        S=A[v]
        new=set(edges)
        new.update(tuple(sorted(e)) for e in combinations(S,2))
        remaining=[x for x in range(n) if x!=v]
        D={x:i for i,x in enumerate(remaining)}
        red=tuple(sorted((D[x],D[y]) for x,y in new if x!=v and y!=v))
        res=min(res,max(len(S),width(n-1,red)))
    return res


def completion_width(n,edges):
    if n==0:return -1
    optional=[e for e in combinations(range(n),2) if e not in edges]
    result=n-1
    for mask in range(1<<len(optional)):
        A=make_graph(n,list(edges)+[e for i,e in enumerate(optional) if mask>>i&1])
        order=peo(A)
        if order is not None:
            k=max(len(A[v]&set(order[i+1:])) for i,v in enumerate(order))
            result=min(result,k)
    return result


def contract(n,edges,e):
    a,b=e
    rem=[i for i in range(n) if i!=b]
    idx={v:i for i,v in enumerate(rem)}
    idx[b]=idx[a]
    E={tuple(sorted((idx[u],idx[v]))) for u,v in edges if idx[u]!=idx[v]}
    return tuple(sorted(E))


def exhaustive_width():
    count=minors=0
    for n in range(0,6):
        E=list(combinations(range(n),2))
        for mask in range(1<<len(E)):
            edges=tuple(e for j,e in enumerate(E) if mask>>j&1)
            w=width(n,edges)
            assert w==completion_width(n,set(edges))
            A=make_graph(n,edges)
            for S in all_sets(n):
                if S:assert min(len(A[x]&S) for x in S)<=w
            for e in edges:
                assert width(n-1,contract(n,edges,e))<=w
                minors+=1
            count+=1
    for n in range(3,10):
        cycle=tuple(sorted({tuple(sorted((v,(v+1)%n))) for v in range(n)}))
        assert width(n,cycle)==2
    print(f"treewidth: {count} graphs, completion vs elimination; {minors} minor contractions; cycles 3..9, degeneracy")


def tree_root(T):
    p={0:None};q=[0];children=[[] for _ in T]
    for x in q:
        for y in T[x]:
            if y not in p:p[y]=x;q.append(y);children[x].append(y)
    assert len(q)==len(T)
    return q,children


def independent(A,S):
    return not any(A[v]&S for v in S)


def dp_independent(A,T,bags):
    order,children=tree_root(T)
    table={};U={}
    for t in reversed(order):
        U[t]=bags[t]|set().union(*(U[s] for s in children[t]))
        F={}
        for mask in all_sets(len(bags[t])):
            S={v for i,v in enumerate(sorted(bags[t])) if i in mask}
            if not independent(A,S):continue
            val=len(S)
            for s in children[t]:
                assert U[s]&bags[t]==bags[s]&bags[t]
                val+=max(score-len(S&bags[s]) for R,score in table[s].items()
                         if set(R)&bags[t]==S&bags[s])
            F[frozenset(S)]=val
        table[t]=F
    return max(table[0].values())


def proper(A,map_):
    return all(map_[u]!=map_[v] for u in map_ for v in A[u] if v in map_)


def dp_color(A,T,bags,q):
    order,children=tree_root(T);P={};ordered=[sorted(X) for X in bags]
    for t in reversed(order):
        tab={}
        for vals in product(range(q),repeat=len(bags[t])):
            c=dict(zip(ordered[t],vals))
            if not proper(A,c):continue
            mul=1
            for s in children[t]:
                overlap=bags[t]&bags[s]
                mul*=sum(num for val,num in P[s].items()
                         if all(c[v]==val[ordered[s].index(v)] for v in overlap))
            tab[vals]=mul
        P[t]=tab
    return sum(P[0].values())


def random_trees():
    r=Random(53005);checks=colorchecks=seps=0
    for _ in range(180):
        n=r.randrange(1,9);m=r.randrange(1,8)
        T=make_graph(m,[(i,r.randrange(i)) for i in range(1,m)])
        sub=[]
        for _ in range(n):
            S={r.randrange(m)}
            for _ in range(r.randrange(m)):
                front=set.union(*(T[i] for i in S))-S
                if not front:break
                S.add(r.choice(sorted(front)))
            sub.append(S)
        bags=[{v for v,S in enumerate(sub) if t in S} for t in range(m)]
        edges=[(u,v) for u,v in combinations(range(n),2) if sub[u]&sub[v] and r.random()<.65]
        A=make_graph(n,edges)
        assert dp_independent(A,T,bags)==max(len(S) for S in all_sets(n) if independent(A,S))
        checks+=1
        for q in (2,3):
            assert dp_color(A,T,bags,q)==sum(proper(A,dict(enumerate(c))) for c in product(range(q),repeat=n))
            colorchecks+=1
        w=[r.randrange(0,6) for _ in range(n)];mass=[0]*m
        for v in range(n):mass[min(sub[v])]+=w[v]
        def comps(Adj,exclude):
            remain=set(range(len(Adj)))-set(exclude);S=[]
            while remain:
                q=[next(iter(remain))];seen=set(q)
                for u in q:
                    for v in Adj[u]&remain:
                        if v not in seen:seen.add(v);q.append(v)
                S.append(seen);remain-=seen
            return S
        centroids=[t for t in range(m) if all(2*sum(mass[u] for u in C)<=sum(mass) for C in comps(T,{t}))]
        assert centroids
        for t in centroids:
            assert all(2*sum(w[v] for v in C)<=sum(w) for C in comps(A,bags[t]))
            seps+=1
    print(f"random decompositions: {checks} independent-set comparisons, {colorchecks} coloring counts, {seps} balanced separators")


def pathwidth_ordering():
    def pw(A):
        n=len(A)
        opt=n
        for seq in permutations(range(n)):
            S=set();w=0
            for v in seq:
                S.add(v)
                w=max(w,sum(bool(A[u]-S) for u in S))
            opt=min(opt,w)
        return opt
    tripod=make_graph(7,[(0,1),(0,2),(0,3),(1,4),(2,5),(3,6)])
    assert pw(tripod)==2
    for n in range(2,8):
        path=make_graph(n,[(i,i+1) for i in range(n-1)])
        star=make_graph(n,[(0,i) for i in range(1,n)])
        assert pw(path)==pw(star)==1
    print("pathwidth ordering: subdivided tripod and paths/stars 2..7 PASS")

if __name__=="__main__":
    exhaustive_width()
    random_trees()
    pathwidth_ordering()
