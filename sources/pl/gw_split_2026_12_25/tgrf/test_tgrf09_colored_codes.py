"""Finite models: colored involutions, residue cells, signed cellular boundaries."""
from itertools import combinations, permutations
from random import Random
from collections import defaultdict


def rank_mod(A,p):
    # Sparse row elimination: a row with no pivot coefficient is unchanged.
    pivots={}
    for row in A:
        row={j:x%p for j,x in enumerate(row) if x%p}
        while row:
            j=min(row)
            if j not in pivots:
                inv=pow(row[j],-1,p)
                pivots[j]={k:v*inv%p for k,v in row.items()}
                break
            c=row[j]
            for k,v in pivots[j].items():
                a=(row.get(k,0)-c*v)%p
                if a: row[k]=a
                else: row.pop(k,None)
    return len(pivots)

def subsets(N):
    return [frozenset(x) for k in range(N+1) for x in combinations(range(N),k)]

def residues(tau,I):
    N=len(tau[0])
    todo=set(range(N));cc=[]
    while todo:
        a=todo.pop();part={a};stack=[a]
        while stack:
            a=stack.pop()
            for i in I:
                b=tau[i][a]
                if b in todo:todo.remove(b);stack.append(b);part.add(b)
        cc.append(frozenset(part))
    return sorted(cc,key=min)

def quotient_cells(tau):
    n=len(tau)-1;N=len(tau[0]);colors=frozenset(range(n+1))
    cells=[[] for _ in range(n+1)]
    lookup={}
    for S in subsets(n+1):
        if not S:continue
        for R in residues(tau,colors-S):
            j=len(cells[len(S)-1])
            cells[len(S)-1].append((S,R))
            for w in R:lookup[S,w]=j
    # Independent equivalence: union-find on every occurrence of each labeled face.
    all_faces=[(S,w) for S in subsets(n+1) if S for w in range(N)]
    parent={x:x for x in all_faces}
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    for S,w in all_faces:
        for i in colors-S:
            parent[root((S,w))]=root((S,tau[i][w]))
    counts=defaultdict(set)
    for S,w in all_faces:
        counts[len(S)-1].add(root((S,w)))
    assert [len(counts[k]) for k in range(n+1)]==list(map(len,cells))
    # Verify all face maps and all boundary squares.
    matrices=[None]
    for k in range(1,n+1):
        columns=[]
        for S,R in cells[k]:
            col={}
            for j,i in enumerate(sorted(S)):
                T=S-{i}
                indices={lookup[T,w] for w in R}
                assert len(indices)==1
                idx=indices.pop()
                assert idx not in col
                col[idx]=(-1)**j
            columns.append(col)
        matrices.append(columns)
    for k in range(2,n+1):
        for col in matrices[k]:
            accum=defaultdict(int)
            for i,a in col.items():
                for j,b in matrices[k-1][i].items():accum[j]+=a*b
            assert not any(accum.values())
    # Every codim-1 cell belongs to exactly two top cells.
    counts=defaultdict(int)
    for col in matrices[n]:
        for idx in col:counts[idx]+=1
    assert len(counts)==len(cells[n-1]) and set(counts.values())=={2}
    # Independent signed matrix rank over odd and even fields.
    ranks={}
    for p in (2,3):
        m=[[] for _ in cells[n-1]]
        for col in matrices[n]:
            for i,row in enumerate(m):row.append(col.get(i,0))
        ranks[p]=rank_mod(m,p)
    cc=residues(tau,colors)
    bip=0
    for comp in cc:
        eps={min(comp):1};stack=[min(comp)];ok=True
        while stack:
            w=stack.pop()
            for row in tau:
                v=row[w]
                if v not in eps:eps[v]=-eps[w];stack.append(v)
                elif eps[v]!=-eps[w]:ok=False
        bip+=ok
    assert len(cells[n])-ranks[2]==len(cc)
    assert len(cells[n])-ranks[3]==bip
    return tuple(map(len,cells)),bip,len(cc)

def matching(N,rng):
    p=list(range(N));rng.shuffle(p);tau=[0]*N
    for a,b in zip(p[::2],p[1::2]):tau[a]=b;tau[b]=a
    return tau

def barycentric_model(top):
    # Build maximal chains independently from permutations of old vertices.
    chains=[]
    for T in top:
        for perm in permutations(T):
            chains.append(tuple(frozenset(perm[:i+1]) for i in range(len(T))))
    n=len(chains[0])-1
    faces=defaultdict(list)
    for i,chain in enumerate(chains):
        for j in range(n+1):
            faces[chain[:j]+chain[j+1:]].append((i,j))
    tau=[[None]*len(chains) for j in range(n+1)]
    for inc in faces.values():
        assert len(inc)==2
        (a,i),(b,j)=inc
        assert i==j
        tau[i][a]=b;tau[i][b]=a
    f=tuple(len({tuple(c[j] for j in I) for c in chains
                 for I in combinations(range(n+1),k+1)}) for k in range(n+1))
    assert quotient_cells(tau)[0]==f

def test():
    for n in range(1,8):
        f,b,c=quotient_cells([[1,0] for _ in range(n+1)])
        from math import comb
        assert f==tuple(comb(n+1,k+1) for k in range(n))+(2,)
        assert b==c==1
    torus=[]
    for i in range(3):
        row=[0]*6
        for j in range(3):
            a,b=j,3+(j+i)%3;row[a]=b;row[b]=a
        torus.append(row)
    assert quotient_cells(torus)==((3,9,6),1,1)
    assert quotient_cells([[1,0,3,2],[2,3,0,1],[3,2,1,0]])==((3,6,4),0,1)
    for n in range(1,5):
        barycentric_model(list(combinations(range(n+2),n+1)))
    # Periodic 3x3 triangulation of a torus, two triangles per square.
    vid=lambda i,j:3*(i%3)+j%3
    tor=[]
    for i in range(3):
        for j in range(3):
            a,b,c,d=vid(i,j),vid(i+1,j),vid(i+1,j+1),vid(i,j+1)
            tor.extend([tuple(sorted((a,b,c))),tuple(sorted((a,c,d)))])
    assert len(set(tor))==18
    barycentric_model(tor)
    rng=Random(901)
    count=0
    for _ in range(1600):
        N=2*rng.randrange(1,7)
        n=rng.randrange(1,6)
        tau=[matching(N,rng) for _ in range(n+1)]
        quotient_cells(tau)
        count+=1
    print(f"PASS 9 explicit codes, 5 barycentric models, {count} random colored graphs dimensions 1–5, residue/face/chain/top homology tests")
if __name__=='__main__':test()
