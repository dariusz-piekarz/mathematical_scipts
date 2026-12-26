"""Finite models for signed intersection matrices and Heegaard stabilization."""
from random import Random
from itertools import permutations, product, combinations
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def snf_invariants(M):
    D=smith_normal_form(M,domain=ZZ)
    diag=[abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
    return M.rows-len(diag),tuple(a for a in diag if a>1)

def sign(p):
    return (-1)**sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))

def test():
    # Same geometric incidence count, different signed counts.
    assert snf_invariants(Matrix([[0]]))==(1,())
    assert snf_invariants(Matrix([[2]]))==(0,(2,))
    assert snf_invariants(Matrix([[1]]))==(0,())
    rng=Random(1401)
    for _ in range(500):
        g=rng.randrange(1,5)
        crossings=[[[rng.choice([-1,1]) for _ in range(rng.randrange(4))] for j in range(g)] for i in range(g)]
        A=Matrix([[sum(crossings[i][j]) for j in range(g)] for i in range(g)])
        N=[[len(crossings[i][j]) for j in range(g)] for i in range(g)]
        count=total=permanent=0
        for perm in permutations(range(g)):
            prod=1
            for i,j in enumerate(perm):prod*=N[i][j]
            permanent+=prod
            for eps in product(*(crossings[i][j] for i,j in enumerate(perm))):
                count+=1
                prod=sign(perm)
                for e in eps:prod*=e
                total+=prod
        assert count==permanent and total==A.det()
        inv=snf_invariants(A)
        if g>1:
            i,j=rng.sample(range(g),2)
            R=A.copy();R[i,:]=R[i,:]+rng.choice([-1,1])*R[j,:]
            assert snf_invariants(R)==inv
            S=A.copy();S[:,i]=S[:,i]+rng.choice([-1,1])*S[:,j]
            assert snf_invariants(S)==inv
        assert snf_invariants(A.diag(A,Matrix([[rng.choice([-1,1])]])))==inv
    # primitive pairs of torus slopes: meridian intersection count
    for p in range(-10,11):
        for q in range(-10,11):
            if gcd(p,q)!=1:continue
            expected=(1,()) if p==0 else (0,() if abs(p)==1 else (abs(p),))
            assert snf_invariants(Matrix([[p]]))==expected
    # Barycentric inequalities for tetrahedral truncations.
    # Work at epsilon=1/10 with a rational grid of denominator 30.
    vertex_cut=21;edge_cut=27;checks=0
    for a in range(31):
        for b in range(31-a):
            for c in range(31-a-b):
                t=[a,b,c,30-a-b-c]
                V=[i for i in range(4) if t[i]>=vertex_cut]
                E=[(i,j) for i,j in combinations(range(4),2)
                   if t[i]+t[j]>=edge_cut and t[i]<=vertex_cut and t[j]<=vertex_cut]
                B=max(t)<=vertex_cut and all(t[i]+t[j]<=edge_cut for i,j in combinations(range(4),2))
                assert V or E or B
                assert len(V)<=1 and len(E)<=1
                if E:
                    i,j=E[0];r=30-t[i]-t[j]
                    assert 0<=r<=3 and 9-r<=t[i]<=21
                checks+=1
    print(f"PASS {checks} exact tetrahedral cutoff grid points")
    print("PASS 3 elementary genus-one diagrams; 500 signed matching/permanent/determinant/Smith and stabilization checks; primitive torus slopes")
if __name__=='__main__':test()
