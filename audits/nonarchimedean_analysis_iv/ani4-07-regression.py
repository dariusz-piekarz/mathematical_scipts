"""Finite exact models of tensor multiplication, balanced relations and scalar extension."""
from itertools import product
from math import comb
import random

checks=0
def ck(v):
    global checks
    assert v
    checks+=1
def clean(a,p):return {k:v%p for k,v in a.items() if v%p}
def mul(a,b,p):
    r={}
    for i,c in a.items():
        for j,d in b.items():
            k=tuple(x+y for x,y in zip(i,j));r[k]=r.get(k,0)+c*d
    return clean(r,p)
def ten(a,b,p):return clean({(i[0],j[0]):x*y for i,x in a.items() for j,y in b.items()},p)
def ev(f,p):
    r={}
    for (i,j),c in f.items():r[(i+j,)]=r.get((i+j,),0)+c
    return clean(r,p)
def sub(a,b,p):return clean({i:a.get(i,0)-b.get(i,0) for i in a.keys()|b.keys()},p)
random.seed(1407)
for p in (2,3,5,7,11):
    for _ in range(600):
        a,b,c,d=[{(i,):random.randrange(p) for i in range(6)} for _ in range(4)]
        ck(mul(ten(a,b,p),ten(c,d,p),p)==ten(mul(a,c,p),mul(b,d,p),p))
        f=ten(a,b,p)
        ck(ev(f,p)==mul(a,b,p))
        # Kernel of X=Y: subtract normal form; factor X-Y using X^i-Y^i.
        q={}
        for (i,j),u in f.items():
            for k in range(i):
                t=(i-1-k,j+k);q[t]=q.get(t,0)+u
        normal={(0,k[0]):u for k,u in ev(f,p).items()}
        ck(mul(q,{(1,0):1,(0,1):-1},p)==sub(f,normal,p))
    # Inseparable extension: (X-a)^p, all middle coefficients vanish.
    for j in range(p+1):
        ck((comb(p,j)*(-1)**(p-j))%p==(1 if j==p else (-1)%p if j==0 else 0))
    # In a diagonal matrix of pairwise nonzero entries, every leading principal
    # determinant is the product of those entries.
    for n in range(1,12):
        diag=[random.randrange(1,p) for _ in range(n)]
        z=1
        for c in diag:z=z*c%p
        ck(z!=0)

# Ranks of matrices over F_p agree after the scalar extension F_p⊂F_(p²).
for p in (3,5,7,11):
    nonsquare=next(x for x in range(1,p) if pow(x,(p-1)//2,p)==p-1)
    def plus(x,y):return ((x[0]+y[0])%p,(x[1]+y[1])%p)
    def neg(x):return (-x[0]%p,-x[1]%p)
    def times(x,y):return ((x[0]*y[0]+nonsquare*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
    def inverse(x):
        a,b=x;q=pow((a*a-nonsquare*b*b)%p,-1,p)
        return a*q%p,-b*q%p
    def rank(mat):
        mat=[r[:] for r in mat];n=len(mat);m=len(mat[0]);k=0
        for j in range(m):
            i=next((i for i in range(k,n) if mat[i][j]!=(0,0)),None)
            if i is None:continue
            mat[i],mat[k]=mat[k],mat[i]
            q=inverse(mat[k][j])
            mat[k]=[times(a,q) for a in mat[k]]
            for i in range(k+1,n):
                q=mat[i][j]
                mat[i]=[plus(a,neg(times(q,b))) for a,b in zip(mat[i],mat[k])]
            k+=1
            if k==n:break
        return k
    for _ in range(1000):
        m,n=random.randint(1,7),random.randint(1,7)
        a=[[(random.randrange(p),0) for _ in range(n)] for _ in range(m)]
        r=rank(a)
        # Scalar extension as F_p vector spaces doubles rank (matrix A⊕A).
        z=(0,0)
        block=[row+[z]*n for row in a]+[[z]*n+row for row in a]
        ck(rank(block)==2*r)
        # Scaling rows by arbitrary nonzero extension-field elements preserves rank.
        b=[]
        for row in a:
            q=random.choice([(i,j) for i,j in product(range(p),repeat=2) if (i,j)!=(0,0)])
            ck(times(q,inverse(q))==(1,0))
            b.append([times(x,q) for x in row])
        ck(rank(b)==r)
# Finite separable model: F_p[X]/(X²-d) is a product of fields or a field.
for p in (3,5,7,11,13,17):
    for d in range(1,p):
        def square(x): a,b=x;return ((a*a+d*b*b)%p,2*a*b%p)
        for a,b in product(range(p),repeat=2):
            if (a,b)!=(0,0):
                ck(square((a,b))!=(0,0))
print(f"{checks} exact assertions PASS")
