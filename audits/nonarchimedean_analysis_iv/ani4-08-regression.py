"""Finite models for Laurent norms, dominant endpoints, reductions and quotient."""
from fractions import Fraction as Q
from itertools import product
import random

checks=0
def ck(v):
    global checks
    assert v
    checks+=1
def vp(x,p):
    def v(n):
        k=0
        while n%p==0:n//=p;k+=1
        return k
    return v(abs(x.numerator))-v(x.denominator)
def exponents(f,p,u):
    m=max(-vp(c,p)+u*i for i,c in f.items())
    return m,[i for i,c in f.items() if -vp(c,p)+u*i==m]
def mul(f,g):
    h={}
    for i,c in f.items():
        for j,d in g.items():h[i+j]=h.get(i+j,0)+c*d
    return {i:c for i,c in h.items() if c}
random.seed(1408)
for p in (2,3,5,7):
    for _ in range(600):
        f,g=[{i:Q(random.choice([1,-1,2,-2,3,-3]))*Q(p)**random.randint(-4,4)
              for i in random.sample(range(-6,7),random.randrange(1,8))}
             for _ in range(2)]
        h=mul(f,g)
        r=Q(random.randint(-6,0),3);s=r+Q(random.randint(0,6),3)
        ends=[]
        for u in (r,s,(r+s)/2):
            a,A=exponents(f,p,u);b,B=exponents(g,p,u);c,C=exponents(h,p,u)
            ck(c==a+b)
            ck(min(C)==min(A)+min(B))
            ck(max(C)==max(A)+max(B))
            ends.append(a)
        ck(ends[2]<=max(ends[:2]))
        ck(max(ends[:2])==max(-vp(c,p)+max(r*i,s*i) for i,c in f.items()))
        # unit criterion from common unique dominant index at endpoints.
        _,A=exponents(f,p,r);_,B=exponents(f,p,s)
        if len(A)==len(B)==1 and A==B:
            for j in range(7):
                _,C=exponents(f,p,r+(s-r)*j/6)
                ck(C==A)
# Finite polynomial quotient X Y = 1: reduce by monomials, and compare Laurent images.
for p in (2,3,5):
    for _ in range(1000):
        f={(i,j):random.randrange(p) for i,j in product(range(5),repeat=2)}
        a={}
        for (i,j),v in f.items():a[i-j]=(a.get(i-j,0)+v)%p
        b={(max(k,0),max(-k,0)):v for k,v in a.items() if v}
        q={}
        for (i,j),v in f.items():
            m=min(i,j)
            for k in range(m):
                ix=(i-m+k,j-m+k);q[ix]=(q.get(ix,0)+v)%p
        h={}
        for (i,j),v in q.items():
            for di,dj,c in ((1,1,1),(0,0,-1)):
                ix=(i+di,j+dj);h[ix]=(h.get(ix,0)+v*c)%p
        ck(all((f.get(k,0)-b.get(k,0)-h.get(k,0))%p==0 for k in f.keys()|b.keys()|h.keys()))
        r=Q(-5,2);s=Q(3,2)
        for i,j in f:
            k=i-j
            ck(max(r*k,s*k)<=s*i-r*j)
# Polyannulus vertices: exact weight comparison and individual maximizing monomial.
for n in (1,2,3,4):
    for _ in range(200):
        rs=[Q(random.randrange(-5,1)) for _ in range(n)]
        ss=[r+Q(random.randint(1,5),2) for r in rs]
        corners=list(product(*zip(rs,ss)))
        alpha=[random.randint(-5,5) for _ in range(n)]
        ck(max(sum(x*u for x,u in zip(alpha,c)) for c in corners)
           ==sum(max(x*r,x*s) for x,r,s in zip(alpha,rs,ss)))
        for c in corners:
            a=[1 if u==s else -1 for u,s in zip(c,ss)]
            sc=sum(x*y for x,y in zip(a,c))
            ck(all(sc>sum(x*y for x,y in zip(a,e)) for e in corners if e!=c))
# Extremal supports of nonzero Laurent polynomials in lexicographic order.
for p in (2,3,5,7):
    for n in (1,2,3):
        for _ in range(250):
            def poly():
                a={tuple(random.randint(-3,3) for _ in range(n)):random.randrange(1,p) for j in range(10)}
                return a
            a,b=poly(),poly()
            c={}
            for i,x in a.items():
                for j,y in b.items():
                    k=tuple(v+w for v,w in zip(i,j))
                    c[k]=(c.get(k,0)+x*y)%p
            c={k:v for k,v in c.items() if v}
            ck(min(c)==tuple(v+w for v,w in zip(min(a),min(b))))
            ck(max(c)==tuple(v+w for v,w in zip(max(a),max(b))))
print(f"{checks} exact assertions PASS")
