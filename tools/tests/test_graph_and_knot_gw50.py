"""Exact finite regressions for GW50 (not substitutes for infinite-space proofs)."""
from collections import deque
from fractions import Fraction
from heapq import heappop, heappush
from itertools import product
from random import Random


def weighted_all(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    rows = []
    for u in range(n):
        best = [float("inf")] * n
        best[u] = 0
        q = [(0, u)]
        while q:
            d, v = heappop(q)
            if d != best[v]:
                continue
            for z, w in adj[v]:
                if d + w < best[z]:
                    best[z] = d + w
                    heappush(q, (d + w, z))
        rows.append(best)
    return rows


def subdivide(n, edges):
    # Keep parallel edges distinct; interior nodes of loops are also distinct.
    adj = [set() for _ in range(n)]
    paths = []
    for u, v, w in edges:
        path = [u]
        for _ in range(w - 1):
            path.append(len(adj))
            adj.append(set())
        path.append(v)
        for a, b in zip(path, path[1:]):
            adj[a].add(b)
            adj[b].add(a)
        paths.append(path)
    return adj, paths


def bfs_all(adj):
    rows = []
    for u in range(len(adj)):
        D = [-1] * len(adj)
        D[u] = 0
        q = deque([u])
        while q:
            v = q.popleft()
            for w in adj[v]:
                if D[w] < 0:
                    D[w] = D[v] + 1
                    q.append(w)
        assert min(D) >= 0
        rows.append(D)
    return rows


def point_types(paths, n):
    points = [(i, None, 0, [(i, 0)]) for i in range(n)]
    for edge, path in enumerate(paths):
        w = len(path) - 1
        for s in range(1, w):
            points.append((path[s], edge, s, [(path[0], s), (path[-1], w - s)]))
    return points


def metric_formula():
    r = Random(50137)
    graphs = cases = 0
    for _ in range(350):
        n = r.randrange(1, 8)
        edges = [(v, r.randrange(v), r.randrange(1, 7)) for v in range(1, n)]
        edges += [(r.randrange(n), r.randrange(n), r.randrange(1, 7))
                  for _ in range(r.randrange(9))]
        D = weighted_all(n, edges)
        adj, paths = subdivide(n, edges)
        independent = bfs_all(adj)
        points = point_types(paths, n)
        for x, e, s, ends in points:
            for y, f, t, other in points:
                d = min(a + D[u][v] + b for (u, a), (v, b) in product(ends, other))
                if e is not None and e == f:
                    d = min(d, abs(s - t))
                assert d == independent[x][y], (edges, x, y, d, independent[x][y])
                cases += 1
        graphs += 1
    print(f"weighted endpoint formula: {graphs} graphs, {cases} exact distance pairs")


def segment(D, x, y):
    return {p for p in range(len(D)) if D[x][p] + D[p][y] == D[x][y]}


def tree_geometry():
    r = Random(50073)
    four = tripod = projections = lipschitz = midpoint = center = 0
    for _ in range(180):
        n = r.randrange(1, 10)
        # Even lengths ensure original vertices have integral midpoint in subdivision.
        edges = [(v, r.randrange(v), 2*r.randrange(1, 5)) for v in range(1, n)]
        adj, paths = subdivide(n, edges)
        D = bfs_all(adj)
        N = len(D)
        for _ in range(220):
            x, y, z, w = [r.randrange(N) for _ in range(4)]
            sums = sorted((D[x][y]+D[z][w],D[x][z]+D[y][w],D[x][w]+D[y][z]))
            assert sums[1] == sums[2]
            four += 1
            X, Y, Z = segment(D,x,y), segment(D,x,z), segment(D,y,z)
            meeting = X & Y & Z
            assert len(meeting)==1
            p = next(iter(meeting))
            for u, v, side in [(x,y,X),(x,z,Y),(y,z,Z)]:
                assert side == segment(D,u,p) | segment(D,p,v)
                assert segment(D,u,p) & segment(D,p,v) == {p}
            tripod += 1
        # The union of paths from one anchor to several points is a convex subtree.
        anchor = r.randrange(N)
        C = {anchor}
        for _ in range(r.randrange(5)):
            C |= segment(D, anchor, r.randrange(N))
        for u, v in product(C, repeat=2):
            assert segment(D,u,v) <= C
        pi = {}
        for x in range(N):
            dmin = min(D[x][y] for y in C)
            nearest = [y for y in C if D[x][y] == dmin]
            assert len(nearest)==1
            p=pi[x]=nearest[0]
            assert all(D[x][y] == D[x][p]+D[p][y] for y in C)
            projections += 1
        for x,y in product(range(N), repeat=2):
            assert D[pi[x]][pi[y]] <= D[x][y]
            lipschitz += 1
        for _ in range(30):
            x,y,z = [r.randrange(n) for _ in range(3)]
            m = [p for p in segment(D,x,y) if 2*D[x][p]==D[x][y]]
            assert len(m)==1
            assert 2*D[m[0]][z]==2*max(D[x][z],D[y][z])-D[x][y]
            midpoint += 1
        A = r.sample(range(n),r.randrange(1,n+1))
        radii = [max(D[x][a] for a in A) for x in range(N)]
        m = [x for x,v in enumerate(radii) if v==min(radii)]
        assert len(m)==1
        diameter = max(D[a][b] for a,b in product(A,repeat=2))
        assert 2*radii[m[0]]==diameter
        center += 1
    cycle = bfs_all([{1,3},{0,2},{1,3},{0,2}])
    assert cycle[0][2]+cycle[1][3] > max(cycle[0][1]+cycle[2][3],cycle[0][3]+cycle[1][2])
    print(f"tree conditions: {four} quadruples, {tripod} tripods, {projections} gates, "
          f"{lipschitz} Lipschitz pairs, {midpoint} midpoint identities, {center} centers, cycle counterexample")


def ladder():
    for N in range(18):
        edges=[]
        for i in range(N+1):
            edges.append((i,N+1+i,Fraction(3,2**i)))
            if i:
                edges += [(i-1,i,Fraction(1,2**i)),(N+i,N+1+i,Fraction(1,2**i))]
        D=weighted_all(2*(N+1),edges)
        assert D[0][N+1] == 2+Fraction(1,2**N)
        assert D[0][N] == 1-Fraction(1,2**N)
    print("ladder and incomplete ray: 18 exact finite prefixes")


def axis():
    # Finite truncations of a two-sided line with identical finite branches.
    # Direct BFS is independent of the asserted displacement formula.
    r = Random(500151)
    nodes=[(i,h) for i in range(-20,21) for h in range(4)]
    index={p:i for i,p in enumerate(nodes)}
    adj=[set() for _ in nodes]
    for i,h in nodes:
        u=index[i,h]
        for p in ((i,h+1),(i+1,0) if h==0 else (i,h+1)):
            if p in index:
                v=index[p];adj[u].add(v);adj[v].add(u)
    D=bfs_all(adj)
    count=0
    for _ in range(1000):
        i,h,k=r.randrange(-12,13),r.randrange(4),r.choice([-7,-5,-3,-1,1,3,5,7])
        x,gx=index[i,h],index[i+k,h]
        distance_to_axis=min(D[x][index[j,0]] for j in range(-20,21))
        assert D[x][gx]==abs(k)+2*distance_to_axis
        count+=1
    print(f"axis displacement: {count} translation checks")


if __name__=="__main__":
    metric_formula()
    tree_geometry()
    ladder()
    axis()
