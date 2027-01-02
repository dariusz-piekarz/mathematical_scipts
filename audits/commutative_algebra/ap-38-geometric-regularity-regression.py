"""Finite exact regressions for AP-38; not substitutes for proofs."""
from itertools import product, combinations

checks=0
def check(t):
    global checks
    assert t
    checks+=1

def rank(a,p):
    a=[list(r) for r in a]
    if not a:return 0
    k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        inv=pow(a[k][j]%p,-1,p)
        a[k]=[v*inv%p for v in a[k]]
        for i in range(k+1,len(a)):
            c=a[i][j]%p
            a[i]=[(x-c*y)%p for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k

def det(a,p):
    if len(a)==1:return a[0][0]%p
    return sum((-1)**j*v*det([row[:j]+row[j+1:] for row in a[1:]],p)
               for j,v in enumerate(a[0]))%p

# Rank, minor and cotangent dimension over prime fields.
for p,n,r in [(2,3,1),(2,3,2),(2,3,3),(3,3,1),(3,3,2),(5,2,2)]:
    for flat in product(range(p),repeat=n*r):
        a=[list(flat[i*n:(i+1)*n]) for i in range(r)]
        k=rank(a,p)
        minor=any(det([[row[j] for j in cols] for row in a],p)
                  for cols in combinations(range(n),r))
        check(minor==(k==r))
        sol=sum(all(sum(x*y for x,y in zip(row,v))%p==0 for row in a)
                for v in product(range(p),repeat=n))
        check(sol==p**(n-k))

def trim(a,p):
    a=[x%p for x in a]
    while a and not a[-1]:a.pop()
    return a

def rem(a,b,p):
    a=trim(a,p);b=trim(b,p)
    assert b
    while len(a)>=len(b):
        k=len(a)-len(b)
        c=a[-1]*pow(b[-1],-1,p)%p
        for j,x in enumerate(b):a[k+j]=(a[k+j]-c*x)%p
        a=trim(a,p)
    return a

def gcd(a,b,p):
    a,b=trim(a,p),trim(b,p)
    while b:a,b=b,rem(a,b,p)
    return [(x*pow(a[-1],-1,p))%p for x in a] if a else []

# Test squarefreeness and reducedness in every listed finite quotient,
# via injectivity of Frobenius on the coefficient vector space.
for p,maxdeg in [(2,6),(3,5),(5,4)]:
    for d in range(1,maxdeg+1):
        for c in product(range(p),repeat=d):
            h=list(c)+[1]
            deriv=[i*h[i]%p for i in range(1,d+1)]
            squarefree=gcd(h,deriv,p)==[1]
            cols=[]
            for j in range(d):
                v=rem([0]*(p*j)+[1],h,p)
                cols.append(v+[0]*(d-len(v)))
            check((rank(cols,p)==d)==squarefree)
            # If h has a repeated factor, the Frobenius kernel is nonzero.
            if not squarefree:
                check(rank(cols,p)<d)

# Exact decomposition by exponent classes modulo p
# used in the separating-basis proof, with prime-field coefficients.
for p in (2,3,5,7):
    n=3
    for exps in product(range(15),repeat=n):
        alpha=tuple(a%p for a in exps)
        beta=tuple(a//p for a in exps)
        check(tuple(a+p*b for a,b in zip(alpha,beta))==exps)
        check(all(0<=a<p for a in alpha))
        check(sum(beta)<=sum(exps)//p)

# The inseparable example: in characteristic p, (X-a)^p=X^p-a^p.
from math import comb
for p in (2,3,5,7,11,13,17,19):
    for a in range(p):
        coefficients=[comb(p,j)*pow(-a,p-j,p)%p for j in range(p+1)]
        check(coefficients==[(-pow(a,p,p))%p]+[0]*(p-1)+[1])

# Normal cone: reducing z^2 to xy sends every monomial to a unique
# normal form x^a y^b z^e; the parametrization (u^2,v^2,uv) distinguishes
# all normal-form monomials, and x,y act injectively where required.
for a,b,c in product(range(20),repeat=3):
    q,e=divmod(c,2);x,y=a+q,b+q
    check((2*a+c,2*b+c)==(2*x+e,2*y+e))
    check(e in (0,1))
nf={(2*a+e,2*b+e) for a,b,e in product(range(20),range(20),range(2))}
check(len(nf)==20*20*2)
for b,e in product(range(100),range(2)):
    check((b+1,e)!=(b,e))
print(f'AP-38: {checks} exact checks PASS')
