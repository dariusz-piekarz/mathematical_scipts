"""Finite permutation representations for cyclic graphs of finite groups."""
from random import Random
from math import gcd,lcm
from collections import deque
from fractions import Fraction

def compose(a,b):return tuple(a[b[i]] for i in range(len(a)))
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def power(a,k):
    if k<0:return power(inv(a),-k)
    p=tuple(range(len(a)))
    while k:p=compose(p,a);k-=1
    return p
def conjugate(t,a):return compose(compose(t,a),inv(t))
def regular(N,m):return tuple(i//m*m+(i+1)%m for i in range(N))
def orbits(a):
    todo=set(range(len(a)));out=[]
    while todo:
        r=min(todo);x=r;row=[]
        while x in todo:
            todo.remove(x);row.append(x);x=a[x]
        assert x==r
        out.append(row)
    return out
def transport(a,b):
    # t a t^-1 = b
    oa,ob=orbits(a),orbits(b)
    assert list(map(len,oa))==list(map(len,ob))
    t=[None]*len(a)
    for A,B in zip(oa,ob):
        for x,y in zip(A,B):t[x]=y
    t=tuple(t)
    assert conjugate(t,a)==b
    return t
def order(a):
    m=1
    for o in orbits(a):m=lcm(m,len(o))
    return m
def image_size(gens):
    e=tuple(range(len(gens[0])));seen={e};todo=deque([e])
    while todo:
        p=todo.popleft()
        for g in gens:
            q=compose(p,g)
            if q not in seen:seen.add(q);todo.append(q)
    return len(seen)

def test():
    # explicit C2*C3 -> C2 x C3, represented regularly on 6 points
    a=tuple((i+3)%6 for i in range(6))
    b=tuple((i+2)%6 for i in range(6))
    assert order(a)==2 and order(b)==3 and image_size([a,b])==6
    assert 1+6*(1-Fraction(1,2)-Fraction(1,3))==2
    rng=Random(1801);relations=0
    for _ in range(250):
        m=[rng.choice([1,2,3,6]) for i in range(rng.randrange(1,5))]
        N=lcm(*m)
        rep=[regular(N,mi) for mi in m];edges=[]
        def edge(u,v):
            d=rng.choice([x for x in range(1,gcd(m[u],m[v])+1)
                          if m[u]%x==0 and m[v]%x==0])
            return (u,v,d,rng.choice([-1,1])*m[u]//d,rng.choice([-1,1])*m[v]//d)
        for i in range(1,len(m)):
            u,v,d,x,y=edge(i-1,i)
            t=transport(power(rep[v],y),power(rep[u],x))
            rep[v]=conjugate(t,rep[v])
            edges.append((u,v,d,x,y,None))
            assert power(rep[u],x)==power(rep[v],y)
            relations+=1
        for i in range(rng.randrange(4)):
            u,v,d,x,y=edge(rng.randrange(len(m)),rng.randrange(len(m)))
            t=transport(power(rep[u],x),power(rep[v],y))
            edges.append((u,v,d,x,y,t))
            relations+=1
        assert all(order(g)==mi for g,mi in zip(rep,m))
        gens=rep+[t for u,v,d,x,y,t in edges if t is not None]
        d=image_size(gens)
        assert all(d%mi==0 for mi in m)
        assert all(d%e[2]==0 for e in edges)
        rank=1+sum(d//e[2] for e in edges)-sum(d//mi for mi in m)
        assert rank>=0
        for u,v,d0,x,y,t in edges:
            A,B=power(rep[u],x),power(rep[v],y)
            assert order(A)==order(B)==d0
            assert (A==B) if t is None else conjugate(t,A)==B
    print(f"PASS C2*C3 explicit kernel index/rank and 250 finite cyclic graph-of-groups models, {relations} verified edge relations")
if __name__=='__main__':test()
