"""Finite models: local residue incidences, dipole surgery, homology."""
from random import Random
from itertools import combinations
from test_tgrf09_colored_codes import residues, subsets, quotient_cells, matching, rank_mod

def restricted(tau,I,R):
    order=sorted(R);index={w:j for j,w in enumerate(order)}
    return [[index[tau[i][w]] for w in order] for i in sorted(I)]

def cells_and_betti(tau,p):
    C=frozenset(range(len(tau)));n=len(C)-1
    cells=[[] for _ in C];lookup={}
    for S in subsets(len(C)):
        if not S:continue
        for R in residues(tau,C-S):
            index=len(cells[len(S)-1])
            cells[len(S)-1].append((S,R))
            for w in R:lookup[S,w]=index
    ranks=[0]
    for k in range(1,n+1):
        m=[[] for _ in cells[k-1]]
        for S,R in cells[k]:
            col={lookup[S-{j},min(R)]:(-1)**i for i,j in enumerate(sorted(S))}
            for i,row in enumerate(m):row.append(col.get(i,0))
        ranks.append(rank_mod(m,p))
    ranks.append(0)
    return tuple(len(cells[k])-ranks[k]-ranks[k+1] for k in range(n+1))

def check_links(tau):
    C=frozenset(range(len(tau)))
    for S in subsets(len(C)):
        if not S or S==C: continue
        I=C-S
        for R in residues(tau,I):
            t=restricted(tau,I,R)
            # Strict cofaces of e in the global code correspond to cells
            # in the complementary-residue code (via colors and support).
            actual=[]
            for U in subsets(len(C)):
                if not S<U:continue
                for Q in residues(tau,C-U):
                    if Q<=R:actual.append((U-S,Q))
            expected=[]
            for V in subsets(len(I)):
                if not V:continue
                V=frozenset(sorted(I)[j] for j in V)
                for Q in residues(tau,I-V):
                    if Q<=R:expected.append((V,Q))
            assert set(actual)==set(expected)
            if len(I)>=2:assert quotient_cells(t)[2]==1
            else:assert len(t[0])==2

def insert_n(tau,i,a):
    N=len(tau[0]);b=tau[i][a]
    out=[list(x)+[None,None] for x in tau]
    for j in range(len(tau)):
        if j==i:
            out[j][a]=N;out[j][N]=a
            out[j][b]=N+1;out[j][N+1]=b
        else:
            out[j][N]=N+1;out[j][N+1]=N
    return out

def cancel(tau,u,v):
    C=frozenset(range(len(tau)));N=len(tau[0])
    J={i for i in C if tau[i][u]==v}
    assert J and J!=C
    assert all(not ({u,v}<=R) for R in residues(tau,C-J))
    keep=[x for x in range(N) if x not in (u,v)]
    remap={x:i for i,x in enumerate(keep)}
    out=[]
    for j in C:
        row=tau[j]
        change={}
        if j not in J:
            a,b=row[u],row[v];change={a:b,b:a}
        out.append([remap[change.get(x,row[x])] for x in keep])
    return out

def partial_residues(tau,I):
    todo=set(range(len(tau[0])));out=[]
    while todo:
        a=todo.pop();part={a};stack=[a]
        while stack:
            a=stack.pop()
            for i in I:
                b=tau[i][a]
                if b is not None and b in todo:
                    todo.remove(b);stack.append(b);part.add(b)
        out.append(frozenset(part))
    return out

def partial_check(tau):
    C=frozenset(range(len(tau)))
    missing=sum(x is None for row in tau for x in row)
    free=[]
    for i in C:
        for R in partial_residues(tau,{i}):
            assert len(R) in (1,2)
            if len(R)==1:free.append((C-{i},R))
    assert len(free)==missing
    # Compare boundary incidence with existence of a missing adjacency
    # in the residue at every proper nonempty face.
    for S in subsets(len(C)):
        if not S or S==C:continue
        I=C-S
        for R in partial_residues(tau,I):
            assert any(q<=R and S<=F for F,q in free)==any(
                tau[i][w] is None for i in I for w in R)
    f=[0]*len(C)
    for S in subsets(len(C)):
        if S:f[len(S)-1]+=len(partial_residues(tau,C-S))
    return f,missing

def test():
    # A two-vertex graph with four colors is S^3; every link is S^2.
    s3=[[1,0] for _ in range(4)]
    check_links(s3)
    for i in range(4):
        I=frozenset(range(4))-{i}
        for R in residues(s3,I):
            assert quotient_cells(restricted(s3,I,R))[0]==(3,3,2)
    torus=[]
    for i in range(3):
        row=[0]*6
        for j in range(3):
            a,b=j,3+(j+i)%3;row[a]=b;row[b]=a
        torus.append(row)
    singular=torus+[torus[0]]
    check_links(singular)
    assert quotient_cells(restricted(singular,{0,1,2},frozenset(range(6))))[0]==(3,9,6)
    assert cells_and_betti(torus,3)==(1,2,1)
    rng=Random(1001)
    checked=0;random_dipoles=0
    for _ in range(600):
        n=rng.randrange(1,5);N=2*rng.randrange(1,5)
        tau=[matching(N,rng) for _ in range(n+1)]
        check_links(tau)
        i=rng.randrange(n+1);a=rng.randrange(N)
        new=insert_n(tau,i,a)
        f,b,c=quotient_cells(tau)
        ff,bb,cc=quotient_cells(new)
        assert b==bb and c==cc
        assert sum((-1)**k*v for k,v in enumerate(f))==sum((-1)**k*v for k,v in enumerate(ff))
        for p in (2,3):assert cells_and_betti(tau,p)==cells_and_betti(new,p)
        assert cancel(new,N,N+1)==tau
        checked+=1
        # All eligible dipoles in arbitrary pseudocomplexes:
        # check connectivity and bipartite implication only, not PL type.
        C=frozenset(range(n+1))
        for u,v in combinations(range(N),2):
            J={i for i in C if tau[i][u]==v}
            if not J or J==C:continue
            if any({u,v}<=R for R in residues(tau,C-J)):continue
            new=cancel(tau,u,v)
            _,b2,c2=quotient_cells(new)
            assert c2==c
            if b==c:assert b2==c2
            random_dipoles+=1
    for n in range(1,5):
        simple=[[None] for _ in range(n+1)]
        assert partial_check(simple)[1]==n+1
        two=[[None,None] for _ in range(n+1)]
        two[0]=[1,0]
        f,b=partial_check(two)
        assert b==2*n and sum((-1)**k*v for k,v in enumerate(f))==1
    for _ in range(400):
        n=rng.randrange(1,5);N=2*rng.randrange(1,6)
        tau=[matching(N,rng) for _ in range(n+1)]
        for row in tau:
            for a,b in enumerate(row):
                if b is not None and a<b and rng.randrange(3)==0:
                    row[a]=row[b]=None
        partial_check(tau)
    print("PASS 8 explicit and 400 randomized partial codes")
    print(f"PASS sphere/torus-link models, {checked} residue-link and n-dipole round trips, {random_dipoles} arbitrary valid dipole reductions")
if __name__=='__main__':test()
