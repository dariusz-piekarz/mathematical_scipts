"""Exact simplex Gram, volume and form-comparison models for DGR-01."""
from fractions import Fraction as Q
from random import Random
from itertools import combinations

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def gram(vs):return [[dot(a,b) for b in vs] for a in vs]
def det(A):
    a=[[Q(x) for x in row] for row in A]
    ans=Q(1)
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None:return Q(0)
        if j!=i:a[i],a[j]=a[j],a[i];ans=-ans
        t=a[i][i];ans*=t
        for j in range(i+1,len(a)):
            f=a[j][i]/t
            for k in range(i+1,len(a)):a[j][k]-=f*a[i][k]
            a[j][i]=0
    return ans
def dist2(a,b):return dot(sub(a,b),sub(a,b))
def from_dist(D):
    n=len(D)-1
    return [[(D[0][i]+D[0][j]-D[i][j])/2 for j in range(1,n+1)] for i in range(1,n+1)]
def quad(G,w):return sum(G[i][j]*w[i]*w[j] for i in range(len(w)) for j in range(len(w)))
def run():
    rng=Random(60121);checks=0
    for n in range(1,6):
        for _ in range(100):
            while True:
                A=[[Q(rng.randrange(-4,5)) for _ in range(n)] for _ in range(n)]
                d=det(A)
                if d:break
            points=[tuple(Q(0) for _ in range(n))]+[tuple(x) for x in A]
            for i in range(n+1):
                order=[i]+[j for j in range(n+1) if j!=i]
                P=[points[j] for j in order]
                G=from_dist([[dist2(a,b) for b in P] for a in P])
                assert G==gram([sub(p,P[0]) for p in P[1:]])
                assert det(G)==d*d
                assert all(det([row[:j] for row in G[:j]])>0 for j in range(1,n+1))
                checks+=1
                scales=[Q(rng.randrange(1,5),2) for _ in range(n)]
                P2=[tuple(v*s for v,s in zip(p,scales)) for p in P]
                H=gram([sub(p,P2[0]) for p in P2[1:]])
                w=[Q(rng.randrange(-9,10),7) for _ in range(n)]
                assert min(scales)**2*quad(G,w)<=quad(H,w)<=max(scales)**2*quad(G,w)
    r=Q(11,20)
    D=[[0,1,1,r*r],[1,0,1,r*r],[1,1,0,r*r],[r*r,r*r,r*r,0]]
    G=from_dist([[Q(v) for v in row] for row in D])
    assert 2*r>1 and r*r<Q(1,3) and det(G)<0
    # square: exact lengths squared of both parts of interior segment
    assert 2*dist2((Q(1),Q(0)),(Q(1,2),Q(1,2)))==1
    print(f"DGR01: {checks} exact Gram/volume and comparison checks, impossible tetrahedron and square models PASS")
if __name__=="__main__":run()
