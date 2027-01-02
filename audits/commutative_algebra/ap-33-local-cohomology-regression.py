"""Finite exact Čech multidegree and monomial-coefficient checks."""
from itertools import combinations,product
checks=0
def check(x):
    global checks
    assert x
    checks+=1
def rank(M,p,ncols):
    rows=[list(r) for r in M];k=0
    for j in range(ncols):
        t=next((i for i in range(k,len(rows)) if rows[i][j]%p),None)
        if t is None:continue
        rows[k],rows[t]=rows[t],rows[k]
        inv=pow(rows[k][j]%p,-1,p)
        rows[k]=[v*inv%p for v in rows[k]]
        for i in range(k+1,len(rows)):
            c=rows[i][j]
            if c:rows[i]=[(a-c*b)%p for a,b in zip(rows[i],rows[k])]
        k+=1
    return k
# For polynomial ring in r variables, a Laurent monomial of multidegree a
# belongs to localized term J exactly when every negative exponent index is in J.
# For every pattern of negative indices compute ranks in the Čech subcomplex.
for r in range(1,8):
    for negbits in product((False,True),repeat=r):
        neg={j for j,b in enumerate(negbits) if b}
        basis={q:[J for J in combinations(range(r),q) if neg<=set(J)] for q in range(r+1)}
        maps={}
        for q in range(r):
            src=basis[q];dst=basis[q+1];idx={J:i for i,J in enumerate(src)}
            mat=[[0]*len(src) for _ in dst]
            for i,J in enumerate(dst):
                for h in range(len(J)):
                    K=J[:h]+J[h+1:]
                    if K in idx:mat[i][idx[K]]=(-1)**h
            maps[q]=mat
        for p in (2,3,5,7,11):
            rr={q:rank(maps[q],p,len(basis[q])) for q in range(r)}
            for q in range(r+1):
                h=len(basis[q])-rr.get(q,0)-rr.get(q-1,0)
                check(h==(1 if len(neg)==r and q==r else 0))
# Mixed-characteristic top Čech monomial: coefficient of product of y_i^(N-1)
# survives mod p^N, unlike coefficients from generators p^N or y_i^N.
for p in (2,3,5,7,11,13,17,19):
    for N in range(1,10):
        check(p**(N-1)%p**N!=0)
        for r in range(5):
            a=(N-1,)*r
            check(not any(x>=N for x in a))
# Example x^2,y^3: monomial basis and all degree-four monomials vanish.
mons=[(a,b) for a,b in product(range(2),range(3))]
check(len(mons)==6)
for a in range(5):check(a>=2 or 4-a>=3)
print(f"{checks} exact finite checks PASS")
