"""Small graph checks for distance-regularity, spectra and local growth."""
from pathlib import Path
import itertools as I
from collections import deque
import numpy as np
import re
p=Path('sources/pl/gw_split_2026_12_25/grf')
s='\n'.join(q.read_text() for q in p.glob('*.tex'))
ls=re.findall(r'\\label\{([^}]+)\}',s);assert len(ls)==len(set(ls))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',s):assert ref in ls,ref
assert 'def:lin10-kronecker' in next(Path('chapters/pl/linear_algebra').glob('10-*.tex')).read_text()

def graphs(k):
    ps=list(I.combinations(range(k),2))
    for mask in range(1<<len(ps)):
        A=np.zeros((k,k),dtype=int)
        for i,(u,v) in enumerate(ps):
            if mask>>i&1:A[u,v]=A[v,u]=1
        yield A
def dist(A):
    k=len(A);D=np.full((k,k),k+1,dtype=int);np.fill_diagonal(D,0);D[A.astype(bool)]=1
    for i in range(k):D=np.minimum(D,D[:,i,None]+D[None,i,:])
    return D
def check_dr(A):
    k=len(A);D=dist(A);diam=D.max();table={}
    if diam>k:return False
    for x,y in I.product(range(k),repeat=2):
        i=D[x,y];ns=np.flatnonzero(A[y])
        q=tuple(int((D[x,ns]==j).sum()) for j in [i-1,i,i+1])
        if i in table and table[i]!=q:return False
        table[i]=q
    spheres=np.array([(D==i).sum(axis=1) for i in range(diam+1)])
    assert np.all(spheres==spheres[:,[0]])
    for i in range(diam):
        assert spheres[i,0]*table[i][2]==spheres[i+1,0]*table[i+1][0]
    mats=[(D==i).astype(int) for i in range(diam+1)]
    for i,x in enumerate(mats):
        y=table[i][1]*x
        if i:y=y+table[i-1][2]*mats[i-1]
        if i<diam:y=y+table[i+1][0]*mats[i+1]
        assert np.array_equal(A@x,y)
    eig=np.linalg.eigvalsh(A)
    assert 1+sum(np.diff(eig)>1e-7)==diam+1
    if diam==2:
        c,a,b=table[1];mu=table[2][0];degree=table[0][2]
        assert degree*(degree-a-1)==(k-degree-1)*mu
        assert np.array_equal(A@A,(degree-mu)*np.eye(k,dtype=int)+(a-mu)*A+mu*np.ones((k,k),dtype=int))
    return True
cases=0;regular=0
for k in range(2,6):
    for A in graphs(k):
        cases+=1
        regular+=check_dr(A)
for d in range(1,6):
    N=1<<d;A=np.zeros((N,N),dtype=int)
    for i in range(N):
        for j in range(d):A[i,i^(1<<j)]=1
    assert check_dr(A)
    expect=sorted(d-2*i for i in range(d+1) for _ in range(__import__('math').comb(d,i)))
    assert np.allclose(np.linalg.eigvalsh(A),expect)
pairs=list(I.combinations(range(5),2))
A=np.array([[int(set(x).isdisjoint(y)) for y in pairs] for x in pairs]);assert check_dr(A)
print(cases,'small graphs classified;',regular,'distance regular; 5 cubes and Petersen PASS')

gs=[A for k in range(1,4) for A in graphs(k)]
checks=0
for A,B in I.product(gs,repeat=2):
    n,m=len(A),len(B);X=np.kron(A,np.eye(m,dtype=int));Y=np.kron(np.eye(n,dtype=int),B);Z=np.kron(A,B)
    ea=np.linalg.eigvalsh(A)[:,None];eb=np.linalg.eigvalsh(B)[None,:]
    for mat,expr,rule in [(X+Y,ea+eb,lambda u,x,v,y:(u==v and B[x,y]) or (x==y and A[u,v])),(Z,ea*eb,lambda u,x,v,y:A[u,v] and B[x,y]),(X+Y+Z,ea+eb+ea*eb,lambda u,x,v,y:(u==v and B[x,y]) or (x==y and A[u,v]) or (A[u,v] and B[x,y]))]:
        verts=list(I.product(range(n),range(m)))
        direct=np.array([[int(bool(rule(u,x,v,y))) for v,y in verts] for u,x in verts])
        assert np.array_equal(mat,direct) and np.allclose(np.linalg.eigvalsh(mat),np.sort(expr.ravel()))
        checks+=1
print(checks,'matrix and spectral product comparisons PASS')

for r in range(21):
    ball={(x,y) for x in range(-r,r+1) for y in range(-r,r+1) if abs(x)+abs(y)<=r}
    assert len(ball)==1+2*r*(r+1)
print('21 lattice balls PASS;',len(ls),'staged labels')
