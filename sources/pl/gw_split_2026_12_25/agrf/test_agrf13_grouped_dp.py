"""Independent brute-force verification of grouped separator DP."""
from itertools import product
from random import Random

def subsets(xs):
    xs=tuple(xs)
    for mask in range(1<<len(xs)):
        yield frozenset(x for i,x in enumerate(xs) if mask>>i&1)

def grouped(n,edges,bags,children,q):
    def dp(t):
        bag=bags[t]
        F={s:len(s) for s in subsets(bag) if all(not(u in s and v in s) for u,v in edges)}
        order=tuple(sorted(bag))
        C={c:1 for c in product(range(q),repeat=len(order))
           if all(c[order.index(u)]!=c[order.index(v)] for u,v in edges if u in bag and v in bag)}
        for child in children[t]:
            Fc,Cc=dp(child)
            inter=bag&bags[child]
            S=tuple(sorted(inter));child_order=tuple(sorted(bags[child]))
            A={}
            for r,val in Fc.items():
                a=r&inter;A[a]=max(A.get(a,-1),val-len(a))
            F={r:val+A[r&inter] for r,val in F.items() if r&inter in A}
            B={}
            for c,val in Cc.items():
                key=tuple(c[child_order.index(v)] for v in S)
                B[key]=B.get(key,0)+val
            C={c:val*B.get(tuple(c[order.index(v)] for v in S),0) for c,val in C.items()}
        return F,C
    a,b=dp(0)
    return max(a.values()),sum(b.values())

def brute(n,edges,q):
    mx=max(len(s) for s in subsets(range(n)) if all(not(u in s and v in s) for u,v in edges))
    cnt=sum(all(c[u]!=c[v] for u,v in edges) for c in product(range(q),repeat=n))
    return mx,cnt

rng=Random(26132026)
for i in range(500):
    n=rng.randrange(8);t=rng.randrange(1,7)
    children=[[] for _ in range(t)];adj=[[] for _ in range(t)]
    for v in range(1,t):
        u=rng.randrange(v);children[u].append(v);adj[v].append(u);adj[u].append(v)
    bags=[set() for _ in range(t)]
    for v in range(n):
        S={rng.randrange(t)}
        for _ in range(rng.randrange(t)):
            nxt={w for a in S for w in adj[a] if w not in S}
            if nxt:S.add(rng.choice(sorted(nxt)))
        for j in S:bags[j].add(v)
    edges={(u,v) for u in range(n) for v in range(u+1,n)
           if any({u,v}<=b for b in bags) and rng.random()<.5}
    for q in (1,2,3):assert grouped(n,edges,bags,children,q)==brute(n,edges,q)
print("1500 grouped separator DP comparisons (independent sets/colorings; empty and repeated bags) PASS")
