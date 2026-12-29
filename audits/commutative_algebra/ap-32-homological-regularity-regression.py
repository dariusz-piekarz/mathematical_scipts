"""Finite exact checks for the linearized Koszul maps and examples."""
from itertools import combinations,product
from math import comb
checks=0
def check(cond):
    global checks
    assert cond
    checks+=1
def rank(matrix,p,ncols):
    A=[list(row) for row in matrix];r=0
    for j in range(ncols):
        k=next((k for k in range(r,len(A)) if A[k][j]%p),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k]
        inv=pow(A[r][j]%p,-1,p)
        A[r]=[a*inv%p for a in A[r]]
        for k in range(r+1,len(A)):
            c=A[k][j]
            if c:A[k]=[(x-c*y)%p for x,y in zip(A[k],A[r])]
        r+=1
    return r
# Linearization lambda_i: wedge^i k^e -> wedge^(i-1) k^e ⊗ k^e.
# The coordinate (I without min(I),min(I)) identifies its unique column.
for e in range(1,11):
    for i in range(1,e+1):
        columns=list(combinations(range(e),i))
        rows={}
        for j,I in enumerate(columns):
            for h,a in enumerate(I):
                key=I[:h]+I[h+1:],a
                rows.setdefault(key,[]).append((j,(-1)**h))
        for j,I in enumerate(columns):
            check(rows[(I[1:],I[0])]==[(j,1)])
        check(len(rows)==i*comb(e,i))
        if e<=6:
            M=[[0]*len(columns) for _ in rows]
            for k,entries in enumerate(rows.values()):
                for j,a in entries: M[k][j]=a
            for p in (2,3,5,7,11,13,17):
                check(rank(M,p,len(columns))==len(columns))
# Examples M=S/(x^a,y^b) over a regular polynomial ring, x,y regular.
# Ordinary Koszul complex on x,y with coefficients M and basis x^i*y^j.
for a,b in product(range(1,7),repeat=2):
    mons=list(product(range(a),range(b))); N=len(mons)
    idx={m:i for i,m in enumerate(mons)}
    X=[[0]*N for _ in range(N)];Y=[[0]*N for _ in range(N)]
    for j,(u,v) in enumerate(mons):
        if (u+1,v) in idx:X[idx[(u+1,v)]][j]=1
        if (u,v+1) in idx:Y[idx[(u,v+1)]][j]=1
    d1=[X[i]+Y[i] for i in range(N)]
    d2=[[-v for v in row] for row in Y]+X
    for p in (2,3,5,7,11):
        for row in d1:
            for j in range(N):check(sum(x*d2[k][j] for k,x in enumerate(row))%p==0)
        r1=rank(d1,p,2*N);r2=rank(d2,p,N)
        check((N-r1,2*N-r1-r2,N-r2)==(1,2,1))
        # socle: kernel of both x and y
        check(N-rank(X+Y,p,N)==1)
print(f"{checks} exact finite checks PASS")
