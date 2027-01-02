"""Finite exact checks for graded Betti numbers and polynomial extension."""
from itertools import product, combinations
from math import comb
checks=0
def check(x):
    global checks
    assert x
    checks+=1
def rank(M,p,ncols):
    rows=[list(row) for row in M]
    r=0
    for j in range(ncols):
        k=next((k for k in range(r,len(rows)) if rows[k][j]%p),None)
        if k is None: continue
        rows[r],rows[k]=rows[k],rows[r]
        a=pow(rows[r][j]%p,-1,p)
        rows[r]=[a*x%p for x in rows[r]]
        for k in range(len(rows)):
            if k!=r and rows[k][j]:
                b=rows[k][j]
                rows[k]=[(x-b*y)%p for x,y in zip(rows[k],rows[r])]
        r+=1
    return r
def koszul_betti(n,monomials,p):
    # Finite monomial quotient, basis represented by exponent tuples.
    mons=set(monomials)
    basis={}
    max_deg=max(map(sum,mons))
    for i in range(n+1):
        for j in range(max_deg+n+1):
            basis[i,j]=[(I,a) for I in combinations(range(n),i)
                        for a in sorted(mons) if len(I)+sum(a)==j]
    dims={}
    for j in range(max_deg+n+1):
        maps={}
        for i in range(1,n+1):
            src=basis[i,j]; dst=basis[i-1,j]
            idx={b:k for k,b in enumerate(dst)}
            mat=[[0]*len(src) for _ in dst]
            for c,(I,a) in enumerate(src):
                for h,v in enumerate(I):
                    out=list(a);out[v]+=1;out=tuple(out)
                    if out in mons:
                        b=(I[:h]+I[h+1:],out)
                        mat[idx[b]][c]+=(-1)**h
            maps[i]=mat
        for i in range(2,n+1):
            a=maps[i-1];b=maps[i]
            for row in a:
                for c in range(len(basis[i,j])):
                    check(sum(x*b[k][c] for k,x in enumerate(row))%p==0)
        for i in range(n+1):
            ra=rank(maps[i],p,len(basis[i,j])) if i>=1 else 0
            rb=rank(maps[i+1],p,len(basis[i+1,j])) if i<n else 0
            h=len(basis[i,j])-ra-rb
            check(h>=0)
            if h:dims[i,j]=h
    return dims
for p in (2,3,5,7,11,13,17):
    for n in range(1,6):
        result=koszul_betti(n,[(0,)*n],p)
        check(result=={(i,i):comb(n,i) for i in range(n+1)})
    check(koszul_betti(2,[(0,0),(1,0),(0,1)],p)=={(0,0):1,(1,2):3,(2,3):2})
    for a in range(1,12):
        check(koszul_betti(1,[(i,) for i in range(a)],p)=={(0,0):1,(1,a):1})
# Polynomial extension sequence for a one-dimensional M over k with T
# acting by lambda. Check explicit telescoping and injectivity in finite degrees.
for p in (2,3,5,7):
    for lam in range(p):
        for coeff in product(range(p),repeat=4):
            ev=sum(c*pow(lam,i,p) for i,c in enumerate(coeff))%p
            h=[sum(coeff[i]*pow(lam,i-1-j,p) for i in range(j+1,len(coeff)))%p
               for j in range(len(coeff)-1)]
            image=[-lam*h[0]]+[h[j-1]-lam*h[j] for j in range(1,len(h))]+[h[-1]]
            check([x%p for x in image]==[(coeff[0]-ev)%p,*coeff[1:]])
            delta=[-lam*coeff[0]]+[coeff[j-1]-lam*coeff[j] for j in range(1,len(coeff))]+[coeff[-1]]
            check(all(x%p==0 for x in delta)==(not any(coeff)))
print(f"{checks} exact finite checks PASS")
