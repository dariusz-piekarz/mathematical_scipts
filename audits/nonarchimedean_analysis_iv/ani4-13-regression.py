"""Finite exact models of the coefficient splitting and Čech comparisons."""
from itertools import combinations, product
from random import Random
r=Random(131)
n=0
def check(x):
    global n
    assert x
    n+=1
def add(a,b,p):
    return {i:(a.get(i,0)+b.get(i,0))%p for i in a.keys()|b.keys() if (a.get(i,0)+b.get(i,0))%p}
def neg(a,p): return {i:-v%p for i,v in a.items() if v%p}
def mul(a,b,p):
    out={}
    for i,x in a.items():
        for j,y in b.items():
            out[i+j]=(out.get(i+j,0)+x*y)%p
    return {i:v for i,v in out.items() if v}
for p in (2,3,5,8,9,25):
    for _ in range(600):
        f=r.randrange(p)
        u={i:r.randrange(1,p) for i in range(-5,6) if r.randrange(2)}
        up={i:v for i,v in u.items() if i>=0}
        um={i+1:-v%p for i,v in u.items() if i<0}
        check(add(up,neg(mul({-1:1},um,p),p),p)==u)
        m=r.randrange(p); const={0:m} if m else {}
        a=add(const,mul({1:1,0:-f%p},up,p),p)
        b=add(const,mul({0:1,-1:-f%p},um,p),p)
        check(add(a,neg(b,p),p)==mul({1:1,0:-f%p},u,p))
        check(all(i>=0 for i in a))
        check(all(i<=0 for i in b))
for p in (2,3,5):
    for _ in range(130):
        k=r.randrange(2,7)
        X=set(range(5))
        cover=[{x for x in X if r.randrange(2)} for i in range(k)]
        j=r.randrange(k);cover[j]=X
        def inter(I):
            return X.intersection(*(cover[i] for i in I))
        def keys(q):
            return [(I,x) for I in combinations(range(k),q+1) for x in inter(I)]
        def d(c,q):
            return {(I,x):sum((-1)**i*c[I[:i]+I[i+1:],x] for i in range(len(I)))%p for I,x in keys(q+1)}
        def h(c,q):
            out={}
            for I,x in keys(q-1):
                out[I,x]=0 if j in I else (-1)**sum(i<j for i in I)*c[tuple(sorted((j,)+I)),x]%p
            return out
        for q in range(k):
            c={key:r.randrange(p) for key in keys(q)}
            dd=d(d(c,q),q+1)
            check(all(v==0 for v in dd.values()))
            dh=d(h(c,q),q-1);hd=h(d(c,q),q+1)
            check(all((dh[key]+hd[key])%p==v for key,v in c.items()))
        c={((),x):r.randrange(p) for x in X}
        check(h(d(c,-1),0)==c)
for _ in range(3000):
    rows=[[r.randrange(7) for _ in range(r.randrange(2,5))] for _ in range(r.randrange(1,5))]
    for row in rows:
        if not max(row): row[0]=1
    chosen=next((i for i,row in enumerate(rows) if row[0]==max(row)),None)
    if chosen is None:
        chosen=r.randrange(len(rows)); rows[chosen][0]=max(rows[chosen])
    vals={}
    for I in product(*(range(len(row)) for row in rows)):
        if 0 not in I: continue
        v=1
        for i,j in enumerate(I): v*=rows[i][j]
        vals[I]=v
    mx=1
    for row in rows: mx*=max(row)
    check(max(vals.values())==mx)
    for I,v in vals.items():
        if v==mx:
            check(all(rows[i][j]==max(rows[i]) for i,j in enumerate(I)))
            check(any(j==0 and rows[i][0]==max(rows[i]) for i,j in enumerate(I)))
# Finite p-adic model of geometric correction using residuals.
for p in (2,3,5,7):
    for k in range(2,10):
        modulus=p**k
        for _ in range(100):
            x=r.randrange(modulus); residual=x; total=0
            unit=r.randrange(1,p)
            for j in range(k):
                # Correct the leading residue digit of x - unit*total.
                assert residual%p**j==0
                digit=(residual//p**j)*pow(unit,-1,p)%p
                correction=digit*p**j
                total=(total+correction)%modulus
                residual=(x-unit*total)%modulus
                check(residual%p**(j+1)==0)
            check(unit*total%modulus==x)
print(f"{n} exact finite assertions PASS")
