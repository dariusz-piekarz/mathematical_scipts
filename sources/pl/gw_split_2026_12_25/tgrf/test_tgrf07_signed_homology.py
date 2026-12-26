"""Signed cellular boundary and independent tree-cotree reduction."""
from random import Random
from itertools import product
from math import gcd
from test_tgrf06_signed_rotations import data, boundary, compatible

def signed_faces(edges, rotation, signs):
    corner={}
    for inc in rotation:
        for u,v in zip(inc,inc[1:]+inc[:1]):
            corner[u,1]=(v,0)
            corner[v,0]=(u,1)
    def band(x):
        d,t=x
        return d^1,t^(signs[d//2]==1)
    remain=set(corner)
    columns=[]
    sides=[[] for e in edges]
    while remain:
        start=min(remain)
        current=start
        c=[0]*len(edges)
        f=len(columns)
        while current in remain:
            d,t=current
            end=band(current)
            remain.remove(current)
            remain.remove(end)
            sign=1 if d%2==0 else -1
            sides[d//2].append((f,sign))
            c[d//2]+=sign
            current=corner[end]
        assert current==start
        columns.append(c)
    if not edges:
        columns=[[]]
    assert all(len(s)==2 for s in sides)
    return columns,sides

def spanning_tree(n, edges, allowed):
    par=list(range(n))
    def root(i):
        while i!=par[i]:
            i=par[i]
        return i
    out=[]
    for i in allowed:
        u,v=edges[i]
        a,b=root(u),root(v)
        if a!=b:
            par[a]=b
            out.append(i)
    assert len(out)==n-1
    return out

def rank_mod(A,p):
    A=[list(map(lambda x:x%p,r)) for r in A]
    if not A: return 0
    z=0
    for j in range(len(A[0])):
        k=next((k for k in range(z,len(A)) if A[k][j]),None)
        if k is None:continue
        A[z],A[k]=A[k],A[z]
        q=pow(A[z][j],-1,p)
        A[z]=[x*q%p for x in A[z]]
        for k in range(z+1,len(A)):
            q=A[k][j]
            A[k]=[(x-q*y)%p for x,y in zip(A[k],A[z])]
        z+=1
    return z

def check(n,edges,rotation,signs):
    columns,sides=signed_faces(edges,rotation,signs)
    f=len(columns);m=len(edges)
    assert f==boundary(n,edges,rotation,signs)
    for c in columns:
        d=[0]*n
        for (u,v),x in zip(edges,c):
            d[u]-=x;d[v]+=x
        assert d==[0]*n
    te=spanning_tree(n,edges,range(m))
    dual=[tuple(f for f,t in pair) for pair in sides]
    b=spanning_tree(f,dual,[i for i in range(m) if i not in te])
    L=[i for i in range(m) if i not in te and i not in b]
    assert len(L)==2-n+m-f
    eps={0:1}
    while len(eps)<f:
        old=len(eps)
        for e in b:
            ((u,s),(v,t))=sides[e]
            if u in eps and v not in eps:eps[v]=-s*t*eps[u]
            if v in eps and u not in eps:eps[u]=-s*t*eps[v]
        assert len(eps)>old
    w=[sum(eps[j]*columns[j][e] for j in range(f)) for e in range(m)]
    assert all(w[e]==0 for e in b)
    assert all(x in [-2,0,2] for x in w)
    o=compatible(n,edges,signs)
    assert (not any(w[e] for e in L))==o
    assert (not any(w))==o
    P=[list(row) for row in zip(*columns)]
    for p in (2,3,5):
        h2=f-rank_mod(P,p)
        h1=m-n+1-rank_mod(P,p)
        assert h2==(1 if o or p==2 else 0)
        assert h1==len(L)-(0 if o or p==2 else 1)
    return len(L),o

def test():
    rng=Random(701)
    examples=[
       (1,[],[[]],[],(0,True)),
       (1,[(0,0)],[[0,1]],[1],(0,True)),
       (1,[(0,0)],[[0,1]],[-1],(1,False)),
       (1,[(0,0)]*2,[[0,2,1,3]],[1,1],(2,True)),
       (1,[(0,0)]*2,[[0,1,2,3]],[-1,-1],(2,False))]
    for n,e,r,s,expected in examples:
        assert check(n,e,r,s)==expected
    counts=[0,0]
    for _ in range(2500):
        n=rng.randrange(1,10)
        e=[(i,rng.randrange(i)) for i in range(1,n)]
        e += [(rng.randrange(n),rng.randrange(n)) for i in range(rng.randrange(15))]
        r=data(n,e,rng)
        s=[rng.choice([-1,1]) for _ in e]
        _,o=check(n,e,r,s)
        counts[o]+=1
    # Exhaustive finite groups, including composite modulus: count
    # images of boundary maps without dividing in the coefficient ring.
    composite=0
    for _ in range(150):
        n=rng.randrange(1,4)
        e=[(i,rng.randrange(i)) for i in range(1,n)]
        e += [(rng.randrange(n),rng.randrange(n)) for i in range(rng.randrange(4))]
        r=data(n,e,rng)
        s=[rng.choice([-1,1]) for _ in e]
        cols,_=signed_faces(e,r,s)
        f=len(cols); m=len(e)
        if f>5: continue
        h=2-n+m-f
        o=compatible(n,e,s)
        for q in (4,6):
            img={tuple(sum(x*c[j] for x,c in zip(a,cols))%q for j in range(m))
                 for a in product(range(q),repeat=f)}
            H2=q**f//len(img)
            H1=q**(m-n+1)//len(img)
            assert H2==(q if o else gcd(q,2))
            assert H1==(q**h if o else q**(h-1)*gcd(q,2))
            composite+=1
    print(f"PASS: {composite} exhaustive composite-group image counts")
    print(f"PASS signed cellular homology: {len(examples)} examples, 2500 signed multigraphs ({counts[0]} nonorientable, {counts[1]} orientable), 7500 finite-field comparisons")
if __name__=='__main__':test()
