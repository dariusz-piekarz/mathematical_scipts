"""Finite models for signed rotation systems and positive planarity certificates."""
from itertools import product, permutations
from random import Random
from collections import defaultdict

def data(n, edges, rng=None):
    incident = [[] for _ in range(n)]
    for k, (u, v) in enumerate(edges):
        incident[u].append(2*k)
        incident[v].append(2*k+1)
    if rng:
        for x in incident:
            rng.shuffle(x)
    return incident

def boundary(n, edges, rotation, signs):
    """Two matchings of endpoints, alternating walks; count components."""
    m = len(edges)
    if not m:
        return n
    corner = {}
    for cyc in rotation:
        for d, e in zip(cyc, cyc[1:]+cyc[:1]):
            corner[2*d+1] = 2*e
            corner[2*e] = 2*d+1
    band = {2*d+t: 2*(d^1)+(t^(signs[d//2]==1))
            for d in range(2*m) for t in (0,1)}
    seen = set()
    b = sum(not cyc for cyc in rotation)
    for x in range(4*m):
        if x not in seen:
            b += 1
            q = x
            while q not in seen:
                seen.add(q)
                r = corner[q]
                seen.add(r)
                q = band[r]
            assert q == x
    return b

def independent_boundary(n, edges, rotation, signs):
    # Literal links between endpoints of free boundary segments,
    # including two copies of coincident pairs.
    parent = {(d,t):(d,t) for inc in rotation for d in inc for t in ('-','+')}
    degree = defaultdict(int)
    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def add(a,b):
        degree[a]+=1
        degree[b]+=1
        parent[root(a)]=root(b)
    for inc in rotation:
        for i,d in enumerate(inc):
            add((d,'+'), (inc[(i+1)%len(inc)],'-'))
    for i, sign in enumerate(signs):
        a,b = 2*i,2*i+1
        for t in ('-','+'):
            mapped = {'-':'+','+':'-'}[t] if sign == 1 else t
            add((a,t),(b,mapped))
    assert all(degree[x] == 2 for x in parent)
    return len({root(x) for x in parent})+sum(not x for x in rotation)

def compatible(n, edges, signs):
    neighbors = defaultdict(list)
    for (u,v), s in zip(edges, signs):
        neighbors[u].append((v,s))
        neighbors[v].append((u,s))
    eps = {}
    for v in range(n):
        if v in eps: continue
        eps[v] = 1
        stack = [v]
        while stack:
            u = stack.pop()
            for w,s in neighbors[u]:
                target = eps[u]*s
                if w not in eps:
                    eps[w]=target
                    stack.append(w)
                elif eps[w]!=target:
                    return False
    return True

def oriented_cycles(rotation):
    succ = {a:b for cyc in rotation for a,b in zip(cyc,cyc[1:]+cyc[:1])}
    remain=set(succ)
    c=sum(not x for x in rotation)
    while remain:
        x=next(iter(remain))
        c+=1
        d=x
        while d in remain:
            remain.remove(d)
            d=succ[d^1]
        assert d==x
    return c

def test():
    rng=Random(601)
    examples=[
        (1,[],[[]],[],1,True),
        (1,[(0,0)],[[0,1]],[1],2,True),
        (1,[(0,0)],[[0,1]],[-1],1,False),
        (1,[(0,0)]*2,[[0,2,1,3]],[1,1],1,True),
        (1,[(0,0)]*2,[[0,1,2,3]],[-1,-1],1,False),
        (2,[(0,1)],[[0],[1]],[-1],1,True),
    ]
    for n,edges,R,N,b in [
        (5,[(i,j) for i in range(1,6) for j in range(i+1,6)],
         [[2,3,4,5],[1,3,4,5],[1,5,2,4],[1,3,2,5],[1,4,2,3]],
         {(2,3),(2,4),(2,5),(3,5)},6),
        (6,[(i,j) for i in range(1,4) for j in range(4,7)],
         [[4,5,6],[4,5,6],[4,6,5],[1,2,3],[1,3,2],[1,2,3]],
         {(2,5),(2,6),(3,6)},4),
    ]:
        dart={(u,v):2*i for i,(u,v) in enumerate(edges)}
        dart.update({(v,u):2*i+1 for i,(u,v) in enumerate(edges)})
        r=[[dart[v,w] for w in inc] for v,inc in enumerate(R,1)]
        signs=[-1 if e in N else 1 for e in edges]
        examples.append((n,[(u-1,v-1) for u,v in edges],r,signs,b,False))
    for n,e,r,s,b,o in examples:
        assert boundary(n,e,r,s)==independent_boundary(n,e,r,s)==b
        assert compatible(n,e,s)==o
    for _ in range(5000):
        n=rng.randrange(1,9)
        e=[(i,rng.randrange(i)) for i in range(1,n)]
        e += [(rng.randrange(n),rng.randrange(n)) for i in range(rng.randrange(0,12))]
        r=data(n,e,rng)
        s=[rng.choice([-1,1]) for _ in e]
        b=boundary(n,e,r,s)
        assert b==independent_boundary(n,e,r,s)
        o=compatible(n,e,s)
        assert o==any(all(x[u]*x[v]==t for (u,v),t in zip(e,s))
                      for x in product([-1,1],repeat=n))
        q=[rng.choice([-1,1]) for _ in range(n)]
        new_r=[cyc if q[v]==1 else list(reversed(cyc)) for v,cyc in enumerate(r)]
        new_s=[t*q[u]*q[v] for (u,v),t in zip(e,s)]
        assert boundary(n,e,new_r,new_s)==b
        chi=n-len(e)+b
        assert (chi<=2 and chi%2==0) if o else chi<=1
        assert boundary(n,e,r,[1]*len(e))==oriented_cycles(r)
    # Exhaustive rotations for small simple benchmark graphs. A cyclic
    # order is unchanged by shifting its first element.
    cases=[(5,[(i,i+1) for i in range(4)],True),
           (4,[(i,(i+1)%4) for i in range(4)],True),
           (4,[(i,j) for i in range(4) for j in range(i+1,4)],True),
           (6,[(i,j) for i in range(3) for j in range(3,6)],False),
           (5,[(i,j) for i in range(5) for j in range(i+1,5)],False)]
    count=0
    for n,e,expected in cases:
        rotations=[]
        for inc in data(n,e):
            rotations.append([[inc[0],*p] for p in permutations(inc[1:])] if inc else [[]])
        found=False
        for r in product(*rotations):
            b=oriented_cycles(r)
            count+=1
            assert b==boundary(n,e,r,[1]*len(e))
            found |= n-len(e)+b==2
        assert found==expected
    print(f"PASS: {len(examples)} examples, 5000 signed connected multigraphs, {count} exhaustive rotations")
if __name__=='__main__':
    test()
