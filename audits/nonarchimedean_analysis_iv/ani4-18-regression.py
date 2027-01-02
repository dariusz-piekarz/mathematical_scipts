"""Finite models: monomial Čech complexes, cohomology dimensions and signs."""
from itertools import combinations, product
from math import comb
from random import Random
r=Random(18);n=0
def check(b):
    global n
    assert b
    n+=1
for p in (2,3,5,7):
    for d in range(1,7):
        V=tuple(range(d+1))
        for mask in range(1<<(d+1)):
            N={i for i in V if mask>>i&1}
            def inds(q):
                if q<0 or q>d:return []
                return [I for I in combinations(V,q+1) if N<=set(I)]
            def delta(c,q):
                return {I:sum((-1)**i*c.get(I[:i]+I[i+1:],0) for i in range(len(I)))%p for I in inds(q+1)}
            if N!=set(V):
                j=min(set(V)-N)
                def h(c,q):
                    return {I:(((-1)**sum(i<j for i in I))*c.get(tuple(sorted((j,)+I)),0))%p if j not in I else 0 for I in inds(q-1)}
            for q in range(d+1):
                for _ in range(4):
                    c={I:r.randrange(p) for I in inds(q)}
                    check(all(x==0 for x in delta(delta(c,q),q+1).values()))
                    if N==set(V):
                        check(len(c)==(1 if q==d else 0));continue
                    dh=delta(h(c,q),q-1);hd=h(delta(c,q),q+1)
                    for I,v in c.items():
                        proj=c.get((j,),0) if not N and q==0 else 0
                        check((dh.get(I,0)+hd.get(I,0))%p==(v-proj)%p)
# Count monomials in the two surviving sign classes by enumerating weak compositions.
def weak(d,total):
    if d==1:yield (total,);return
    for i in range(total+1):
        for rest in weak(d-1,total-i):yield (i,)+rest
for d in range(1,6):
    for m in range(-13,14):
        pos=list(weak(d+1,m)) if m>=0 else []
        neg=[tuple(-1-b for b in a) for a in weak(d+1,-m-d-1)] if m<=-d-1 else []
        check(len(pos)==(comb(m+d,d) if m>=0 else 0))
        check(len(neg)==(comb(-m-1,d) if m<=-d-1 else 0))
        check(all(sum(a)==m and min(a)>=0 for a in pos))
        check(all(sum(a)==m and max(a)<0 for a in neg))
# Perfect monomial pairing and Euler polynomial in low degrees.
from math import factorial,prod
for d in range(1,5):
    for m in range(0,7):
        pos=list(weak(d+1,m))
        for a,b in product(pos,repeat=2):
            z=tuple(x-y-1 for x,y in zip(a,b))
            check((max(z)<0)==(a==b))
    for m in range(-20,21):
        e=comb(m+d,d) if m>=0 else ((-1)**d*comb(-m-1,d) if m<=-d-1 else 0)
        check(e*factorial(d)==prod(m+j for j in range(1,d+1)))
print(f"{n} exact finite assertions PASS")
