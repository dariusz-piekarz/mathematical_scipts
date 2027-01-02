#!/usr/bin/env python3
"""GW31: independent exact checks of Park's configuration and lattice models."""
from fractions import Fraction as F
from random import Random
from math import gcd
from test_graph_and_knot_gw23 import det,rank

def dot(a,b): return a[0]*b[0]-sum(x*y for x,y in zip(a[1:],b[1:]))
def add(*vs):return [sum(a) for a in zip(*vs)]
def scale(k,v):return [k*x for x in v]
def matmul(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def Q(p):
    n=p-1
    return [[(-p-2 if i==0 else -2) if i==j else int(abs(i-j)==1) for j in range(n)] for i in range(n)]
def inv(p):
    return [[-F(((p+1)*min(i,j)+1)*(p-1-max(i,j)),p*p) for j in range(p-1)] for i in range(p-1)]
def run():
    groups=0
    e=[[int(i==j) for i in range(14)] for j in range(14)]
    h=e[0];f=add(scale(3,h),*map(lambda a:scale(-1,a),e[1:10]))
    v=[add(e[4],scale(-1,e[7])),add(e[1],scale(-1,e[4])),
       add(h,*map(lambda a:scale(-1,a),e[1:4])),add(e[2],scale(-1,e[5])),
       add(e[5],scale(-1,e[9])), add(e[3],scale(-1,e[6])),add(e[6],scale(-1,e[8]))]
    S=add(scale(4,f),e[9],*map(lambda a:scale(-2,a),e[10:]))
    assert dot(f,f)==0 and dot(S,S)==-9
    assert add(*[scale(m,w) for m,w in zip([1,2,3,2,1,2,1],v)])==f
    G=[[dot(x,y) for y in v] for x in v]
    assert rank(G)==6
    edges={(0,1),(1,2),(2,3),(3,4),(2,5),(5,6)}
    for i in range(7):
        for j in range(7):
            assert G[i][j]==(-2 if i==j else int(tuple(sorted((i,j))) in edges))
            groups+=1
    C=[S]+list(reversed(v[:5]))
    assert [[dot(a,b) for b in C] for a in C]==Q(7)
    assert [dot(v[5],x) for x in C]==[0,0,0,1,0,0]
    assert [dot(f,x) for x in v]==[0]*7
    assert rank(C)==6
    # General rational plumbing formula, independent matrix multiplication.
    for p in range(2,34):
        A=Q(p);B=inv(p);n=p-1
        assert matmul(A,B)==[[int(i==j) for j in range(n)] for i in range(n)]
        assert det(A)==(-1)**n*p*p
        assert all(gcd((p+1)*i+1,p*p)==1 for i in range(n)) if p==7 else gcd((p+1)*(n-1)+1,p*p)==1
        r=F(2)
        for k in range(p-3):r=2-1/r
        assert (F(p+2)-1/r if p>=3 else F(p+2))==F(p*p,p-1)
        for k in range(1,n+1):
            assert det([row[:k] for row in A[:k]])==(-1)**k*((p+1)*k+1)
            groups+=1
        # Boundary presentation, all meridians expressed in last/first generator.
        u=[(p+1)*i+1 for i in range(n)]
        assert all(sum(a*b for a,b in zip(row,u))%(p*p)==0 for row in A)
        assert gcd(u[-1],p*p)==1
        for x in range(p*p if p<=15 else 0):
            assert (F((p-1)*x*p,p*p).denominator==1)==(x%p==0)
            if p==7: assert (F(6*x,7).denominator==1)==(x%7==0)
            groups+=1
    assert (3*41-25)%49==0 # mu_3 = 3 mu_5
    # Linear algebra splitting over Q, not over Z: projection to plumbing.
    rng=Random(311225);B=inv(7)
    for _ in range(1000):
        x=[rng.randrange(-7,8) for i in range(14)]
        c=[dot(x,a) for a in C]
        y=[sum(a*b for a,b in zip(row,c)) for row in B]
        pr=add(*[scale(k,a) for k,a in zip(y,C)])
        z=add(x,scale(-1,pr))
        assert all(dot(z,a)==0 for a in C)
        assert dot(pr,z)==0
        assert dot(x,x)==dot(pr,pr)+dot(z,z)
        groups+=1
    # Determinant scaling from sublattice index 7, illustrative integral models.
    for _ in range(320):
        A=[[int(i==j) for j in range(8)] for i in range(8)]
        A[0][0]=7
        for j in range(1,8):A[0][j]=rng.randrange(-6,7)
        G=matmul(list(zip(*A)),matmul([[int(i==j)*(1 if i==0 else -1) for j in range(8)] for i in range(8)],A))
        assert det(A)==7 and det(G)==-49
        groups+=1
    assert 16-7+1==10 and -12+6==-6 and 2*10+3*(-6)==2
    print(f"GW31: {groups} exact control groups PASS")
if __name__=="__main__":run()
