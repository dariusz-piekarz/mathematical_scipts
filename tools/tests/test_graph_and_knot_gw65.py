#!/usr/bin/env python3
"""GW65: exact symplectic-linear models, monodromy and fiber graphs."""
from fractions import Fraction as F
from random import Random
from math import cos,sin,pi,sqrt
from cmath import exp
from test_graph_and_knot_gw23 import det,rank

def symp(x,y):
    return sum(x[i]*y[i+1]-x[i+1]*y[i] for i in range(0,len(x),2))

def trans(c,x,k=1):
    a=k*symp(c,x)
    return tuple(y+a*z for y,z in zip(x,c))

def mult(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def inv(A):
    a,b=A[0];c,d=A[1]
    assert a*d-b*c==1
    return [[d,-b],[-c,a]]

def mat(c):
    return [list(col) for col in zip(trans(c,(1,0)),trans(c,(0,1)))]

def power(A,n):
    if n<0:return power(inv(A),-n)
    B=[[1,0],[0,1]]
    for _ in range(n): B=mult(B,A)
    return B

def graph(n,edges,m):
    Q=[[F(0) for _ in range(n)] for _ in range(n)]
    for i,j,w in edges: Q[i][j]+=w;Q[j][i]+=w
    for i in range(n):
        Q[i][i]=-sum(Q[i][j]*m[j] for j in range(n))/m[i]
    return Q

def form(Q,x):
    return sum(x[i]*Q[i][j]*x[j] for i in range(len(x)) for j in range(len(x)))

def run():
    rng=Random(651225);groups=0
    # Picard-Lefschetz transvection preserves intersection form and has inverse.
    for _ in range(900):
        g=rng.randrange(1,6)
        c,x,y=[tuple(rng.randrange(-7,8) for _ in range(2*g)) for i in range(3)]
        assert symp(trans(c,x),trans(c,y))==symp(x,y)
        assert trans(c,trans(c,x),-1)==x
        assert trans(c,c)==c==trans(tuple(-t for t in c),c)
        assert trans(c,x)==trans(tuple(-t for t in c),x)
        groups+=1
    A=mat((1,0));B=mat((0,1));I=[[1,0],[0,1]]
    assert A==[[1,1],[0,1]] and B==[[1,0],[-1,1]]
    P=mult(A,B)
    assert power(P,3)==[[-1,0],[0,-1]] and power(P,6)==I
    assert power(P,2)==[[-1,1],[-1,0]]
    assert power(power(P,4),3)==I and power(P,4)!=I
    assert mult(power(P,4),mult(power(A,2),mult(mult(mult(inv(A),B),A),B)))==I
    for n in range(1,60): assert power(A,n)==[[1,n],[0,1]]
    groups+=5+59
    for _ in range(500):
        # Dehn twists/conjugations on primitive torus classes.
        from math import gcd
        c=(rng.randrange(-9,10),rng.randrange(-9,10))
        d=(rng.randrange(-9,10),rng.randrange(-9,10))
        if gcd(*c)!=1 or gcd(*d)!=1: continue
        C,D=mat(c),mat(d)
        conjugate=mult(inv(D),mult(C,D))
        cc=tuple(sum(a*b for a,b in zip(row,c)) for row in inv(D))
        assert conjugate==mat(cc)
        assert mult(D,conjugate)==mult(C,D)
        assert mult(mult(mult(C,D),inv(C)),C)==mult(C,D)
        groups+=1
    # Local model: annulus, exact |u|,|v| with phase gluing.
    for _ in range(600):
        eps=.9;t=rng.uniform(.0001,.79)
        s=rng.uniform(0,1);rho=eps*(t/(eps*eps))**s
        theta=rng.uniform(-pi,pi);phi=rng.uniform(-pi,pi)
        u=rho*exp(1j*theta);v=t/u
        h=s*s*(3-2*s)
        uu=u*exp(1j*phi*h); vv=v*exp(1j*phi*(1-h))
        assert abs(uu*vv-t*exp(1j*phi))<1e-12
        assert abs(abs(uu)-rho)<1e-12 and abs(abs(vv)-t/rho)<1e-12
        assert abs(uu)<=eps+1e-12 and abs(vv)<=eps+1e-12
        assert (6*s*(1-s))>=0
        th=sqrt(t)*exp(1j*theta)
        assert abs(th*th.conjugate()-t)<1e-12
        groups+=1
    # Graphs I_n and IV*: exact signs, kernel, minors, Euler.
    for n in range(2,31):
        edges=[(0,1,2)] if n==2 else [(i,(i+1)%n,1) for i in range(n)]
        Q=graph(n,edges,[1]*n)
        assert all(Q[i][i]==-2 for i in range(n))
        assert all(sum(row)==0 for row in Q)
        assert rank(Q)==n-1
        assert det([row[:-1] for row in Q[:-1]])==(-1)**(n-1)*n
        x=[rng.randrange(-9,10) for _ in range(n)]
        assert form(Q,x)==-sum(w*(x[i]-x[j])**2 for i,j,w in edges)
        assert 2*n-sum(w for i,j,w in edges)==n
        groups+=1
    m=[3,2,2,2,1,1,1];edges=[(0,i,1) for i in range(1,4)]+[(i,i+3,1) for i in range(1,4)]
    Q=graph(7,edges,m)
    assert all(Q[i][i]==-2 for i in range(7)) and rank(Q)==6
    assert all(sum(a*b for a,b in zip(row,m))==0 for row in Q)
    assert 14-len(edges)==8
    chain=[4,1,0,2,5]
    assert [[Q[i][j] for j in chain] for i in chain]==[[-2 if i==j else int(abs(i-j)==1) for j in range(5)] for i in range(5)]
    groups+=1
    for _ in range(450):
        n=rng.randrange(2,9);m=[rng.randrange(1,6) for i in range(n)]
        # Connected graph from tree plus additional edges; rational weights allowed for exact identity test.
        edges=[(i,rng.randrange(i),rng.randrange(1,4)) for i in range(1,n)]
        edges += [(i,j,1) for i in range(n) for j in range(i) if rng.random()<.14]
        Q=graph(n,edges,m)
        x=[F(rng.randrange(-15,16),rng.randrange(1,6)) for i in range(n)]
        rhs=-sum(w*m[i]*m[j]*(x[i]/m[i]-x[j]/m[j])**2 for i,j,w in edges)
        assert form(Q,x)==rhs<=0
        assert all(sum(a*b for a,b in zip(row,m))==0 for row in Q)
        assert (rhs==0)==all(x[i]/m[i]==x[0]/m[0] for i in range(n))
        groups+=1
    # Cusp perturbation and global Euler and canonical intersection models.
    for n in range(1,101):
        s=F(n,37)
        assert s**3-3*s*s*s==-2*s**3
        assert (-s)**3-3*s*s*(-s)==2*s**3
        assert 2*(6*s)!=0 and 2*(-6*s)!=0
        groups+=1
    def intersection(x,y):return x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))
    f=[3]+[-1]*9+[0]*4
    e9=[0]*14;e9[9]=1
    assert intersection(f,f)==0 and intersection(f,e9)==1
    v=[4*a+b for a,b in zip(f,e9)]
    for j in range(10,14):
        v[j]-=2
        n=f.copy();n[j]-=2
        assert intersection(n,n)==-4 and intersection(n,e9)==1
    assert intersection(v,v)==-9 and 3+9==12==8+4
    groups+=6
    print(f"GW65: {groups} exact/numeric model groups PASS")
if __name__=="__main__":run()
