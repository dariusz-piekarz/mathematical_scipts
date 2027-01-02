"""Finite models for GW16: side pairing links and metric/cellular operators."""
from collections import Counter, defaultdict
from itertools import product,combinations
from random import Random
from math import cos,sin,pi
import numpy as np

class DSU:
    def __init__(self,n):self.p=list(range(n))
    def root(self,i):
        while self.p[i]!=i:i=self.p[i]
        return i
    def merge(self,i,j):self.p[self.root(i)]=self.root(j)

def check_gluing(n,pairs,orient):
    corners=DSU(3*n);ends=DSU(6*n);dual=DSU(n)
    def corner(s,k):return 3*(s//3)+(s%3+k)%3
    for (a,b),flip in zip(pairs,orient):
        dual.merge(a//3,b//3)
        for k in (0,1):
            l=k^flip
            corners.merge(corner(a,k),corner(b,l))
            ends.merge(2*a+k,2*b+l)
    link_edges=defaultdict(list)
    for t in range(n):
        for v in range(3):
            s1=3*t+v;s2=3*t+(v-1)%3
            link_edges[corners.root(3*t+v)].append((ends.root(2*s1),ends.root(2*s2+1)))
    for es in link_edges.values():
        degree=Counter(x for e in es for x in e)
        assert set(degree.values())=={2}
        ll=DSU(6*n)
        for u,v in es:ll.merge(u,v)
        assert len({ll.root(v) for v in degree})==1
    # Equivalence of corners never crosses a triangle-dual component.
    classes=defaultdict(set)
    for v in range(3*n):classes[corners.root(v)].add(dual.root(v//3))
    assert all(len(s)==1 for s in classes.values())
    return len(link_edges)

def pairings(items):
    if not items:
        yield [];return
    a=items[0]
    for b in items[1:]:
        for p in pairings([x for x in items if x not in (a,b)]):
            yield [(a,b)]+p

def test_gluing():
    checks=links=0
    for p in pairings(list(range(6))):
        for flips in product((0,1),repeat=3):
            links+=check_gluing(2,p,flips);checks+=1
    rng=Random(163)
    for _ in range(220):
        n=2*rng.randrange(1,7);s=list(range(3*n));rng.shuffle(s)
        p=list(zip(s[::2],s[1::2]))
        links+=check_gluing(n,p,[rng.randrange(2) for _ in p]);checks+=1
    return checks,links

def assemble(P,faces):
    n=len(P)
    edges=sorted({e for t in faces for e in combinations(sorted(t),2)})
    ids={e:i for i,e in enumerate(edges)}
    D=np.zeros((len(edges),n))
    for k,(i,j) in enumerate(edges):D[k,i]=-1;D[k,j]=1
    w=np.zeros(len(edges));mass=np.zeros(n);L=np.zeros((n,n))
    for t in faces:
        i,j,k=t
        U=P[j]-P[i];V=P[k]-P[i]
        det=float(np.linalg.det(np.stack([U,V])))
        area=abs(det)/2
        assert area>1e-8
        for x in t:mass[x]+=area/3
        # Independent local gradients from the affine interpolation problem.
        mat=np.stack([U,V])
        grads=np.array([np.linalg.solve(mat,[-1.,-1.]),np.linalg.solve(mat,[1.,0.]),np.linalg.solve(mat,[0.,1.])])
        L[np.ix_(t,t)]+=area*(grads@grads.T)
        for a,b in combinations(sorted(t),2):
            c,=set(t)-{a,b}
            u=P[a]-P[c];v=P[b]-P[c]
            w[ids[a,b]]+=np.dot(u,v)/(2*abs(np.linalg.det(np.stack([u,v]))))
    return D,w,mass,L

def test_metric():
    rng=Random(164);models=neg=0
    for _ in range(180):
        n=rng.randrange(4,10)
        P=np.array([(rng.uniform(-.1,.1),rng.uniform(-.1,.1))]+[(rng.uniform(.7,1.3)*cos(2*pi*i/n),rng.uniform(.7,1.3)*sin(2*pi*i/n)) for i in range(n)])
        faces=[(0,1+i,1+(i+1)%n) for i in range(n)]
        D,w,m,L=assemble(P,faces)
        assert np.allclose(L,D.T@(w[:,None]*D),atol=1e-10)
        assert np.allclose(L@np.ones(n+1),0,atol=1e-10)
        # Exact-space positive form, with arbitrary positive orthogonal complement.
        Q,_,_=np.linalg.svd(D,full_matrices=True);r=n
        E=Q[:,:r];U=Q[:,r:]
        H=E.T@(w[:,None]*E)
        assert min(np.linalg.eigvalsh(H))>1e-10
        G=E@H@E.T+U@U.T
        assert min(np.linalg.eigvalsh(G))>1e-10
        assert np.allclose(D.T@G@D,L,atol=1e-10)
        spec=np.linalg.eigvalsh(L/np.sqrt(m[:,None]*m[None,:]))
        assert abs(spec[0])<1e-9 and spec[1]>1e-8
        scale=rng.uniform(.25,4)
        D2,w2,m2,L2=assemble(scale*P,faces)
        assert np.allclose(w,w2) and np.allclose(L,L2) and np.allclose(m2,scale**2*m)
        spec2=np.linalg.eigvalsh(L2/np.sqrt(m2[:,None]*m2[None,:]))
        assert np.allclose(spec2,spec/scale**2,atol=1e-9)
        models+=1;neg+=sum(w<0)
    # Check explicit tetrahedron, and isometric hinge.
    P=np.array([[-2**-.5,0,0],[2**-.5,0,0],[0,2**-.5,0],[0,0,2**-.5]])
    dist=lambda u,v:np.linalg.norm(P[u]-P[v])
    assert np.isclose(dist(0,1),2**.5)
    assert all(np.isclose(dist(u,v),1) for u,v in combinations(range(4),2) if (u,v)!=(0,1))
    for a in range(101):
        phi=a*pi/200;d=np.array([0,-cos(phi),sin(phi)])
        assert np.isclose(np.linalg.norm(d),1) and np.isclose(np.linalg.norm(d-np.array([1,0,0])),2**.5)
    return models,int(neg),101

if __name__=="__main__":
    print("GW16 side-glued models, vertex links:",test_gluing())
    print("GW16 metric complexes, negative diagonal weights, hinge settings:",test_metric())
