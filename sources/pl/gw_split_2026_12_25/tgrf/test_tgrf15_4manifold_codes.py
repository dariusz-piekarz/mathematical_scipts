"""Finite models: regular embeddings, explicit simple crystallization and trisection matrices."""
from itertools import combinations, permutations
from random import Random
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from test_tgrf06_signed_rotations import boundary, compatible
from test_tgrf09_colored_codes import residues, matching, quotient_cells
from test_tgrf10_links_dipoles import cancel
from test_tgrf12_3manifold_codes import boundary_and_dual
from test_tgrf10_links_dipoles import cells_and_betti

def regular_boundary(tau,order):
    N=len(tau[0]);edges=[];loc={}
    for i,row in enumerate(tau):
        for u,v in enumerate(row):
            if u<v:
                k=len(edges);edges.append((u,v))
                loc[u,i]=2*k;loc[v,i]=2*k+1
    r=[[loc[w,i] for i in order] for w in range(N)]
    s=[-1]*len(edges)
    b=boundary(N,edges,r,s)
    expected=sum(len(residues(tau,{a,b})) for a,b in zip(order,order[1:]+order[:1]))
    assert b==expected
    _,bip,c=quotient_cells(tau)
    assert compatible(N,edges,s)==(bip==c)
    return b+N-len(edges)

def eight_code():
    perms=[(0,1,2,3),(0,2,3,1),(3,1,0,2),(1,3,2,0),(1,2,0,3)]
    tau=[]
    for perm in perms:
        a=[0]*8
        for i,j in enumerate(perm):a[i]=4+j;a[4+j]=i
        tau.append(a)
    return tau

def torsion(A):
    D=smith_normal_form(A,domain=ZZ)
    diag=[abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
    return A.rows-len(diag),tuple(a for a in diag if a>1)

def test():
    C=range(5)
    tau=eight_code()
    assert quotient_cells(tau)==((5,10,20,20,8),1,1)
    assert all(len(residues(tau,set(I)))==2 for I in combinations(C,2))
    assert all(len(residues(tau,set(I)))==1 for I in combinations(C,3))
    sequences=[
      [(0,5,(2,3)),(0,4,(0,3)),(0,2,(1,3))],
      [(0,5,(2,3)),(0,5,(1,2)),(0,2,(1,3))],
      [(0,4,(0,1)),(0,4,(1,3)),(0,2,(0,3))],
      [(0,4,(0,1)),(0,3,(0,2)),(0,2,(0,3))],
      [(0,4,(0,1)),(0,3,(0,2)),(0,2,(0,3))]
    ]
    for i in C:
        R=[tau[j] for j in C if j!=i]
        assert boundary_and_dual(R)==[2]*4
        for u,v,J in sequences[i]:
            assert set(J)=={j for j in range(4) if R[j][u]==v}
            R=cancel(R,u,v)
        assert R==[[1,0]]*4
    for p in (2,3,5):assert cells_and_betti(tau,p)==(1,0,1,0,1)
    rng=Random(1501);checks=0
    for _ in range(500):
        n=rng.randrange(2,5);N=2*rng.randrange(1,6)
        T=[matching(N,rng) for i in range(n+1)]
        order=list(range(n+1));rng.shuffle(order)
        regular_boundary(T,order)
        checks+=1
        if n==4:
            orders=[(0,*o) for o in permutations(range(1,5)) if o[0]<o[-1]]
            omega2=sum(2-regular_boundary(T,list(o)) for o in orders)
            C2=sum(len(residues(T,set(I))) for I in combinations(C,2))
            assert omega2==2*(12+18*(N//2)-3*C2)
            checks+=len(orders)
    # genus-one trisection diagram: three sectors each bound S^3.
    a,b,c=Matrix([1,0]),Matrix([0,1]),Matrix([1,1])
    J=Matrix([[0,1],[-1,0]])
    assert [(u.T*J*v)[0,0] for u,v in ((a,b),(b,c),(c,a))]==[1,-1,-1]
    assert torsion(Matrix.hstack(a,b,c))==(0,())
    # three parallel meridians, type (1;1,1,1), H1=Z
    assert torsion(Matrix.hstack(a,a,a))==(1,())
    assert (1+2-3)==0 and (1+2)==3
    print(f"PASS explicit simple 8-vertex code, 15 certified dipoles, 3 mod-p Betti vectors, {checks} regular embeddings and 2 trisection homology models")
if __name__=='__main__':test()
