"""Finite models of thin triangles, projections, quasi-geodesics, and grid obstructions."""
from collections import deque
from random import Random


def path(adj, a, b):
    q=deque([a]); prev={a:None}
    while q:
        v=q.popleft()
        if v==b: break
        for w in adj[v]:
            if w not in prev:
                prev[w]=v; q.append(w)
    result=[]
    while b is not None:
        result.append(b); b=prev[b]
    return result[::-1]


def test_trees():
    rng=Random(5701); checked=0
    for _ in range(120):
        n=rng.randrange(8,65)
        adj=[[] for _ in range(n)]
        for v in range(1,n):
            u=rng.randrange(v); adj[v].append(u);adj[u].append(v)
        dist=[[len(path(adj,a,b))-1 for b in range(n)] for a in range(n)]
        for _ in range(18):
            a,b,c,x,y=[rng.randrange(n) for _ in range(5)]
            ab,bc,ca=[set(path(adj,u,v)) for u,v in [(a,b),(b,c),(c,a)]]
            assert ab<=bc|ca and bc<=ab|ca and ca<=ab|bc
            p=min(ab,key=lambda w:dist[x][w]);q=min(ab,key=lambda w:dist[y][w])
            if dist[x][p]>0 and 2*dist[x][y]<=dist[x][p]:
                assert p==q
            # Explicit quasi-geodesic parametrized by graph steps and
            # a=1, minimal additive slack for the finite walk.
            walk=[x]
            for k in range(rng.randrange(1,21)):
                walk.append(rng.choice(adj[walk[-1]]))
            slack=max(j-i-dist[walk[i]][walk[j]] for i in range(len(walk)) for j in range(i,len(walk)))
            J=set(path(adj,walk[0],walk[-1]))
            D=3+slack # theorem with delta=0, a=1
            assert max(min(dist[w][v] for v in J) for w in walk)<=D
            assert max(min(dist[w][v] for w in walk) for v in J)<=2*D
            checked+=1
    return checked


def test_grids():
    checked=0
    for n in range(1,51):
        # Distances in Z^2 are L1. The chosen detour is a geodesic.
        A=(0,0);B=(2*n,0);C=(0,2*n);P=(2*n,2*n)
        d=lambda a,b:abs(a[0]-b[0])+abs(a[1]-b[1])
        assert d(B,P)+d(P,C)==d(B,C)
        sides=[(0,j) for j in range(2*n+1)]+[(j,0) for j in range(2*n+1)]
        assert min(d(P,x) for x in sides)==2*n
        checked+=1
    return checked


def test_orbits_and_boundary():
    # An orbit of Z acting by translation by m on the integer line:
    # quotient has m vertices and trivial stabilizer. The chosen R=m-1
    # gives a finite generator set and the inequalities of the proof.
    count=0
    for m in range(1,21):
        R=m-1
        S=(2*R+1)//m
        for g in range(-30,31):
            length=(abs(g)+S-1)//S
            displacement=m*abs(g)
            assert length-1<=displacement<=(2*R+1)*length
            count+=1
    # In a rooted tree, common-prefix length determines distance at
    # a shared depth. Subdivision of every edge preserves ray branches.
    rng=Random(5702)
    for _ in range(500):
        n=rng.randrange(1,25)
        a=[rng.randrange(3) for _ in range(n)]
        j=rng.randrange(n+1);b=a[:j]
        if j<n:
            b.append((a[j]+1)%3)
            b+= [rng.randrange(3) for _ in range(n-j-1)]
        def prefix(x,y):
            k=0
            while k<min(len(x),len(y)) and x[k]==y[k]:k+=1
            return k
        assert prefix(a,b)==j
        # The subdivision encoding repeats a token with an intermediate
        # marker unique to that branch; distance scales by two.
        sa=[z for x in a for z in [(x,0),(x,1)]]
        sb=[z for x in b for z in [(x,0),(x,1)]]
        assert len(sa)+len(sb)-2*prefix(sa,sb)==2*(len(a)+len(b)-2*j)
        count+=1
    return count

if __name__=='__main__':
    print(f'GW57: {test_trees()} tree/projection/quasigeodesic cases, {test_grids()} grid triangles, {test_orbits_and_boundary()} orbit/ray cases')
