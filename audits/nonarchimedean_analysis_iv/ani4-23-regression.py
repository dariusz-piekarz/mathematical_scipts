"""Finite exact Čech monomial and twisted Hom regression; not a proof of GAGA."""
from itertools import combinations, product
from math import comb
from random import Random

checks = 0
def eq(a,b):
    global checks
    assert a == b, (a,b)
    checks += 1

def rank(a, p):
    if not a:
        return 0
    a = [list(row) for row in a]
    r = 0
    for j in range(len(a[0])):
        k = next((k for k in range(r,len(a)) if a[k][j] % p),None)
        if k is None:
            continue
        a[k],a[r] = a[r],a[k]
        inv = pow(a[r][j] % p,-1,p)
        a[r] = [(x*inv)%p for x in a[r]]
        for k in range(r+1,len(a)):
            c = a[k][j]
            a[k] = [(x-c*y)%p for x,y in zip(a[k],a[r])]
        r += 1
        if r == len(a):
            break
    return r

for n in range(1,6):
    V = tuple(range(n+1))
    for signs in product([0,1],repeat=n+1):
        neg = {i for i in V if signs[i]}
        basis = [[I for I in combinations(V,q+1) if neg <= set(I)] for q in range(n+1)]
        ds = []
        for q in range(n):
            matrix = []
            for J in basis[q+1]:
                row = [0]*len(basis[q])
                for i in range(len(J)):
                    I = J[:i]+J[i+1:]
                    if I in basis[q]:
                        row[basis[q].index(I)] = (-1)**i
                matrix.append(row)
            ds.append(matrix)
        for q in range(n-1):
            for row in ds[q+1]:
                for j in range(len(basis[q])):
                    eq(sum(row[k]*ds[q][k][j] for k in range(len(row))),0)
        for p in (2,3,5,7,11):
            rr = [0]+[rank(d,p) for d in ds]+[0]
            for q in range(n+1):
                expected = int((not neg and q==0) or (neg==set(V) and q==n))
                eq(len(basis[q])-rr[q]-rr[q+1],expected)

def compositions(m,n):
    if n==1:
        yield (m,)
    elif m>=0:
        for i in range(m+1):
            for rest in compositions(m-i,n-1):
                yield (i,)+rest

for n in range(1,6):
    for m in range(-15,16):
        h0 = list(compositions(m,n+1)) if m>=0 else []
        hn = list(compositions(-m-n-1,n+1)) if m<=-n-1 else []
        eq(len(h0),comb(m+n,n) if m>=0 else 0)
        eq(len(hn),comb(-m-1,n) if m<=-n-1 else 0)
        for x in h0:
            eq(sum(x),m)
        for x in hn:
            eq(sum(-k-1 for k in x),m)

# Composition of graded Hom sections: addition of multidegrees and
# exact polynomial multiplication, independent evaluation.
rng = Random(23)
for p in (2,3,5,7,11):
    for _ in range(200):
        n = rng.randrange(2,5)
        degrees = [rng.randrange(5) for i in range(3)]
        f,g,h = [{x:rng.randrange(p) for x in compositions(d,n)} for d in degrees]
        def mul(a,b):
            c={}
            for x,u in a.items():
                for y,v in b.items():
                    z=tuple(i+j for i,j in zip(x,y))
                    c[z]=(c.get(z,0)+u*v)%p
            return {k:v for k,v in c.items() if v}
        def ev(a,t):
            return sum(c*__import__('math').prod(pow(y,x,p) for x,y in zip(k,t)) for k,c in a.items())%p
        fg=mul(f,g)
        eq(mul(fg,h),mul(f,mul(g,h)))
        t=tuple(rng.randrange(p) for i in range(n))
        eq(ev(fg,t),ev(f,t)*ev(g,t)%p)
        for x in fg:
            eq(sum(x),degrees[0]+degrees[1])
# Factor a p-small Laurent unit into positive and negative units modulo p^N.
for p in (2,3,5,7):
    N=5;mod=p**N
    def add(a,b):
        return {k:v for k in a.keys()|b.keys() if (v:=(a.get(k,0)+b.get(k,0))%mod)}
    def neg(a):return {k:-v%mod for k,v in a.items()}
    def mul(a,b):
        c={}
        for i,x in a.items():
            for j,y in b.items():c[i+j]=(c.get(i+j,0)+x*y)%mod
        return {k:v for k,v in c.items() if v}
    one={0:1}
    def inv1(h):
        s,t=one,one
        for j in range(1,N):
            t=mul(t,neg(h));s=add(s,t)
        return s
    for _ in range(200):
        h={k:p*rng.randrange(1,p**(N-1)) for k in range(-3,4)}
        original=add(one,h);pos=negpart=one
        for j in range(3):
            a={k:v for k,v in h.items() if k>=0};b={k:v for k,v in h.items() if k<0}
            pos=mul(pos,add(one,a));negpart=mul(negpart,add(one,b))
            h=mul(neg(mul(a,b)),mul(inv1(a),inv1(b)))
            eq(mul(mul(pos,negpart),add(one,h)),original)
        eq(h,{})
        eq(mul(pos,negpart),original)
        eq(all(k>=0 for k in pos),True)
        eq(all(k<=0 for k in negpart),True)
print(f'{checks} exact assertions PASS')
