"""Finite models: 4-colored codes, dual skeletons and lens-space torsion."""
from random import Random
from itertools import combinations
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from test_tgrf09_colored_codes import residues, subsets, quotient_cells, matching
from test_tgrf10_links_dipoles import restricted

C=frozenset(range(4))
def lens(p,q):
    reps=sorted({min(((a+2*r)%(2*p),(b+2*q*r)%(2*p)) for r in range(p))
                 for a in range(2*p) for b in range(2*p)})
    idx={x:i for i,x in enumerate(reps)}
    def key(a,b):
        return min(((a+2*r)%(2*p),(b+2*q*r)%(2*p)) for r in range(p))
    tau=[]
    for i in C:
        row=[]
        for a,b in reps:
            if i<2:A,B=a+(1 if a%2==i else -1),b
            else:A,B=a,b+(1 if b%2==i-2 else -1)
            row.append(idx[key(A,B)])
        tau.append(row)
    for row in tau:
        for i,j in enumerate(row):assert i!=j and row[j]==i
    return tau

def code_cells(tau):
    cells=[[] for _ in C];lookup={}
    for S in subsets(4):
        if not S:continue
        for R in residues(tau,C-S):
            index=len(cells[len(S)-1])
            cells[len(S)-1].append((S,R))
            for w in R:lookup[S,w]=index
    return cells,lookup

def h1_torsion(cells,lookup):
    # Project integral cycles onto non-tree edges; this is a Z-basis
    # because the boundary map of a graph is the incidence matrix.
    n=len(cells[0]);edges=[]
    for S,R in cells[1]:
        a,b=sorted(S);w=min(R)
        edges.append((lookup[frozenset({a}),w],lookup[frozenset({b}),w]))
    par=list(range(n))
    def root(a):
        while par[a]!=a:a=par[a]
        return a
    tree=[]
    for j,(u,v) in enumerate(edges):
        U,V=root(u),root(v)
        if U!=V:par[U]=V;tree.append(j)
    assert len(tree)==n-1
    rest=[j for j in range(len(edges)) if j not in tree]
    M=[[0]*len(cells[2]) for _ in rest]
    idx={e:i for i,e in enumerate(rest)}
    for j,(S,R) in enumerate(cells[2]):
        for i,a in enumerate(sorted(S)):
            k=lookup[S-{a},min(R)]
            if k in idx:M[idx[k]][j]=(-1)**i
    if not rest:return 0,[]
    D=smith_normal_form(Matrix(M),domain=ZZ)
    diag=[abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
    return len(rest)-len(diag),[x for x in diag if x>1]

def boundary_and_dual(tau):
    bchi=[]
    for J in combinations(range(4),3):
        for R in residues(tau,set(J)):
            t=restricted(tau,set(J),R)
            f,b,c=quotient_cells(t)
            assert c==1
            chi=f[0]-f[1]+f[2]
            expected=(
                sum(sum(Q<=R for Q in residues(tau,set(I))) for I in combinations(J,2))-len(R)//2)
            assert chi==expected
            bchi.append(chi)
    cycles=0
    for I in combinations(range(4),2):
        for R in residues(tau,set(I)):
            cycles+=1
            assert len(R)%2==0
            assert all(tau[i][w] in R for i in I for w in R)
    assert 2*(cycles-len(tau[0]))==sum(bchi)
    return bchi

def test():
    S3=[[1,0] for _ in C]
    cells,lookup=code_cells(S3)
    assert tuple(map(len,cells))==(4,6,4,2) and h1_torsion(cells,lookup)==(0,[])
    n=0
    for p in range(2,11):
        for q in range(1,p):
            if gcd(p,q)!=1:continue
            tau=lens(p,q)
            cells,lookup=code_cells(tau)
            assert tuple(map(len,cells))==(4,4*p+4,8*p,4*p)
            assert boundary_and_dual(tau)==[2]*4
            assert h1_torsion(cells,lookup)==(0,[p])
            n+=1
    rng=Random(1201)
    for _ in range(250):
        N=2*rng.randrange(1,7)
        tau=[matching(N,rng) for _ in C]
        boundary_and_dual(tau)
    print(f"PASS S3, {n} lens-space codes (exact integral Smith form), 250 random boundary/dual Euler identities")
if __name__=='__main__':test()
