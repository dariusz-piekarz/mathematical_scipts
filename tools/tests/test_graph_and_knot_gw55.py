"""Oriented dual incidence, weighted coboundaries and Whitney checks for GW55."""
from fractions import Fraction as F
from itertools import combinations
from math import sqrt, isclose
from random import Random


def signed_boundary(face):
    return [(face[:i]+face[i+1:], (-1)**i) for i in range(len(face))]


def incidence(faces, edges, vertex_count):
    d0 = [[int(v == b)-int(v == a) for v in range(vertex_count)]
          for a, b in edges]
    d1 = [[sum(s*((a,b)==e)-s*((b,a)==e) for (a,b), s in signed_boundary(f))
           for e in edges] for f in faces]
    return d0, d1


def matvec(a, x):
    return [sum(c*v for c, v in zip(row, x)) for row in a]


def trans(a):
    return list(map(list, zip(*a)))


def test_dual():
    rng = Random(55)
    cases = 0
    # Spheres formed by two cones on a polygon. Orient faces globally.
    for n in range(3, 25):
        faces = [(n,i,(i+1)%n) for i in range(n)]
        faces += [(n+1,(i+1)%n,i) for i in range(n)]
        undirected = sorted({tuple(sorted(e)) for f in faces for e in combinations(f, 2)})
        for _ in range(8):
            edges = [e if rng.randrange(2) else e[::-1] for e in undirected]
            d0, d1 = incidence(faces, edges, n+2)
            assert all(matvec(d1, x)==[0]*len(faces) for x in trans(d0))
            # The boundary of a dual edge points from right to left;
            # assemble its incidences from triangle cyclic orientation.
            bdual1 = [[0]*len(edges) for f in faces]
            bdual2 = [[0]*(n+2) for e in edges]
            for i,(u,v) in enumerate(edges):
                left = [j for j,(a,b,c) in enumerate(faces)
                        if (u,v) in [(a,b),(b,c),(c,a)]]
                right = [j for j,(a,b,c) in enumerate(faces)
                         if (v,u) in [(a,b),(b,c),(c,a)]]
                assert len(left)==len(right)==1
                bdual1[left[0]][i]=1
                bdual1[right[0]][i]=-1
                bdual2[i][u]=1
                bdual2[i][v]=-1
            assert bdual1==d1
            assert bdual2==[[-v for v in row] for row in d0]
            assert all(matvec(bdual1,x)==[0]*len(faces) for x in trans(bdual2))
            g = [[F(rng.randint(1,99),rng.randint(1,99)) for _ in range(size)]
                 for size in (n+2,len(edges),len(faces))]
            for p,d,dual in [(1,d0,trans(bdual2)),(2,d1,trans(bdual1))]:
                omega = [F(rng.randint(-9,9),rng.randint(1,9)) for _ in g[p]]
                weighted = [a*b for a,b in zip(g[p],omega)]
                adj = [a/b for a,b in zip(matvec(trans(d),weighted),g[p-1])]
                via_star = [(-1)**p*a/b for a,b in zip(matvec(dual,weighted),g[p-1])]
                assert adj==via_star
                u = [F(rng.randint(-9,9)) for _ in g[p-1]]
                assert sum(a*b for a,b in zip(matvec(d,u),weighted)) == sum(a*b*c for a,b,c in zip(u,g[p-1],adj))
                cases += 1
    return cases


def test_metric():
    rng = Random(551)
    checked = 0
    for _ in range(1500):
        # Acute triangle with base (0,0)--(1,0) and apex (x,y).
        x,y = rng.uniform(.15,.85), rng.uniform(.7,1.3)
        cy=(x*x+y*y-x)/(2*y)
        assert 0<cy<y
        cot=(x*(x-1)+y*y)/y
        assert cot>0 and isclose(cy,.5*cot,rel_tol=1e-13)
        center=(.5,cy)
        def area(a,b,c):
            return abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2
        verts=[(0.,0.),(1.,0.),(x,y)]
        parts=[]
        for i in range(3):
            a,b=verts[i],verts[(i+1)%3]
            m=((a[0]+b[0])/2,(a[1]+b[1])/2)
            parts.extend([area(a,m,center),area(b,m,center)])
        assert min(parts)>0 and isclose(sum(parts),y/2,rel_tol=1e-13)
        # Exact Whitney identity evaluated at arbitrary barycentric point.
        f=[F(rng.randint(-10,10)) for _ in range(3)]
        l0,l1=F(1,7),F(2,7)
        lam=[l0,l1,1-l0-l1]
        grad=[(-1,-1),(1,0),(0,1)]  # reference triangle
        for k in range(2):
            target=sum(f[i]*grad[i][k] for i in range(3))
            val=sum((f[j]-f[i])*(lam[i]*grad[j][k]-lam[j]*grad[i][k])
                    for i,j in combinations(range(3),2))
            assert target==val
        checked+=1
    # Tetrahedron spectrum via row sum and restriction to sum-zero vectors.
    a=2.5
    scale=4/(3*a*a)
    L=[[scale*(4*int(i==j)-1) for j in range(4)] for i in range(4)]
    assert all(isclose(v,0,abs_tol=1e-14) for v in matvec(L,[1]*4))
    for k in range(3):
        v=[int(i==k)-int(i==3) for i in range(4)]
        assert all(isclose(x,4*scale*y,abs_tol=1e-14) for x,y in zip(matvec(L,v),v))
    return checked


if __name__ == '__main__':
    print(f'GW55: {test_dual()} exact dual-adjoint cases; {test_metric()} metric/Whitney cases')
