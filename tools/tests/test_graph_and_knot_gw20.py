"""Finite exact checks for ideal face pairings and normalized cusp lengths."""
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from random import Random


# Vertex order: left, upper, right, lower in Thurston, GT3M, ch. 1 p.4.
PAIRINGS = [(1,2,3,0),(3,0,1,2),(3,1,2,0),(0,2,1,3)]
SINGLE = {(0,1),(0,2),(1,3)}
DOUBLE = {(0,3),(1,2),(2,3)}
DIRECTED = [
    {(0,1):1,(0,2):1,(3,1):1,(0,3):2,(2,1):2,(2,3):2},
    {(0,1):1,(0,2):1,(3,1):1,(3,0):2,(1,2):2,(3,2):2},
]


class Partition:
    def __init__(self,items):
        self.parent={x:x for x in items}
    def root(self,v):
        while self.parent[v]!=v:
            v=self.parent[v]
        return v
    def merge(self,u,v):
        self.parent[self.root(u)]=self.root(v)
    def groups(self):
        ans=defaultdict(set)
        for v in self.parent:
            ans[self.root(v)].add(v)
        return list(ans.values())


def figure_eight_pairings():
    verts=Partition(product(range(2),range(4)))
    edges=Partition((t,i,j) for t in range(2) for i,j in combinations(range(4),2))
    link_vertices=Partition((t,i,j) for t in range(2) for i in range(4) for j in range(4) if j!=i)
    link_sides=Partition((t,i,f) for t in range(2) for i in range(4) for f in range(4) if f!=i)
    edge_link=defaultdict(list)
    for f,p in enumerate(PAIRINGS):
        assert sum(p[i]>p[j] for i,j in combinations(range(4),2))%2==1
        face=[i for i in range(4) if i!=f]
        for i in face:
            verts.merge((0,i),(1,p[i]))
            link_sides.merge((0,i,f),(1,p[i],p[f]))
            for j in face:
                if i!=j:
                    link_vertices.merge((0,i,j),(1,p[i],p[j]))
        for i,j in combinations(face,2):
            x=(0,i,j); y=(1,*sorted((p[i],p[j])))
            edges.merge(x,y)
            edge_link[x].append(y);edge_link[y].append(x)
            if (i,j) in DIRECTED[0]:
                assert DIRECTED[1][p[i],p[j]]==DIRECTED[0][i,j]
            else:
                assert DIRECTED[1][p[j],p[i]]==DIRECTED[0][j,i]
    assert set(p[f] for f,p in enumerate(PAIRINGS))==set(range(4))
    assert len(verts.groups())==1
    assert {frozenset(g) for g in edges.groups()}=={
        frozenset((t,i,j) for t in range(2) for i,j in SINGLE),
        frozenset((t,i,j) for t in range(2) for i,j in DOUBLE)}
    for g in edges.groups():
        assert len(g)==6
        reached=set()
        todo=[next(iter(g))]
        while todo:
            x=todo.pop()
            if x in reached:continue
            reached.add(x)
            assert len(edge_link[x])==2
            todo.extend(edge_link[x])
        assert reached==g
    assert [len(g) for g in link_vertices.groups()]==[6]*4
    assert [len(g) for g in link_sides.groups()]==[2]*12
    assert 4-12+8==0
    return 1


def add(u,v):
    return u[0]+v[0],u[1]+v[1]


def scale(a,u):
    return a*u[0],a*u[1]


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def norm2(u):
    return u[0]**2+u[1]**2


def norm_length2(u,v,p,q):
    return Fraction(norm2(add(scale(p,u),scale(q,v))),det(u,v))


def cusp_lengths():
    rng=Random(20261225)
    checks=0
    for _ in range(1000):
        u=(rng.randint(-7,7),rng.randint(-7,7))
        v=(rng.randint(-7,7),rng.randint(-7,7))
        if not det(u,v):continue
        if det(u,v)<0:v=scale(-1,v)
        p,q=rng.randint(-12,12),rng.randint(-12,12)
        if gcd(p,q)!=1:continue
        # Compose integral basis changes with determinant one.
        a,b,c,d=1,0,0,1
        for _ in range(4):
            k=rng.randint(-4,4)
            if rng.randrange(2):a,b=a+k*c,b+k*d
            else:c,d=c+k*a,d+k*b
        assert a*d-b*c==1
        up=add(scale(a,u),scale(b,v))
        vp=add(scale(c,u),scale(d,v))
        pp,qq=d*p-c*q,-b*p+a*q
        assert det(up,vp)==det(u,v)
        length=norm_length2(u,v,p,q)
        assert length==norm_length2(up,vp,pp,qq)
        assert length==norm_length2(scale(5,u),scale(5,v),p,q)
        # Exact identity for Im(tau') via determinant and norm.
        im=Fraction(det(u,v),norm2(u))
        imp=Fraction(det(up,vp),norm2(up))
        assert imp==im/Fraction(norm2(up),norm2(u))
        checks+=1
    assert checks>500
    assert norm_length2((1,0),(0,2),1,0)==Fraction(1,2)
    assert norm_length2((1,0),(0,2),0,1)==2
    assert norm_length2((1,0),(0,2),1,1)==Fraction(5,2)
    assert norm_length2((1,0),(1,2),0,1)==Fraction(5,2)
    return checks+4


if __name__=="__main__":
    print("GW20 face pairing and cusp lattice exact models PASS:",figure_eight_pairings()+cusp_lengths())
