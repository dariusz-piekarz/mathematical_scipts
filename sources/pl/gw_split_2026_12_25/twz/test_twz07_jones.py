"""Independent state enumeration by endpoint unions for Jones/Temperley–Lieb."""
from itertools import product
from collections import Counter
import math


def bracket(strands, word, closure=True):
    out=Counter()
    for smooth in product((0,1), repeat=len(word)):
        # at each layer k, strand labels index points 0,...,r-1.
        N=strands*(len(word)+1)
        parent=list(range(N))
        def root(i):
            while parent[i]!=i:
                parent[i]=parent[parent[i]];i=parent[i]
            return i
        def union(i,j):
            a,b=root(i),root(j)
            if a!=b: parent[a]=b
        exp=0
        for k,(g,q) in enumerate(zip(word,smooth)):
            i=abs(g)-1; top=k*strands;bot=(k+1)*strands
            # q=0 identity, q=1 Temperley–Lieb e_i.
            exp+=(1 if g>0 else -1)*(1 if q==0 else -1)
            for j in range(strands):
                if q==0 or j not in (i,i+1):
                    union(top+j,bot+j)
            if q==1:
                union(top+i,top+i+1);union(bot+i,bot+i+1)
        if closure:
            for j in range(strands):union(j,len(word)*strands+j)
            loops=len({root(i) for i in range(N)})
            # delta^(loops-1) = (-1)^k (A^2 + A^-2)^k.
            k=loops-1
            for j in range(k+1):
                out[exp+2*k-4*j]+=(-1)**k*math.comb(k,j)
        else:
            endpoints=list(range(strands))+list(range(len(word)*strands,N))
            # canonical boundary partition; repeated endpoints for len=0 allowed.
            groups={}
            for q,v in enumerate(endpoints):
                groups.setdefault(root(v),[]).append(q)
            part=tuple(sorted(tuple(x) for x in groups.values()))
            loops=len({root(i) for i in range(N)})-len(groups)
            for j in range(loops+1):
                out[(part,exp+2*loops-4*j)]+=(-1)**loops*math.comb(loops,j)
    return {k:v for k,v in out.items() if v}


def normalized(strands,word):
    w=sum(1 if g>0 else -1 for g in word)
    return {k-3*w:(-1 if w%2 else 1)*v for k,v in bracket(strands,word).items()}

assert normalized(2,(1,1,1))=={-4:1,-12:1,-16:-1}
assert normalized(2,(1,1))=={-2:-1,-10:-1}
assert normalized(3,(1,-2,1,-2))=={8:1,4:-1,0:1,-4:-1,-8:1}
for r in (2,3,4):
    for j in range(1,r):
        for s in (-1,1):
            assert bracket(r,(s*j,-s*j),False)==bracket(r,(),False)
for p,q,r in product((-1,1),repeat=3):
    if (p,q,r) in ((1,-1,1),(-1,1,-1)):continue
    assert bracket(3,(p,2*q,r),False)==bracket(3,(2*r,q,2*p),False)
# all signed braid words of length <=5; mirror and exponent parity.
count=0
for n in range(1,6):
    for w in product((1,-1,2,-2),repeat=n):
        a=normalized(3,w)
        assert normalized(3,tuple(-g for g in w))=={-k:v for k,v in a.items()}
        perm=[0,1,2]
        for g in w:
            j=abs(g)-1
            perm[j],perm[j+1]=perm[j+1],perm[j]
        visited=set();r=0
        for i in range(3):
            if i not in visited:
                r+=1
                while i not in visited:visited.add(i);i=perm[i]
        assert all(k%4==2*(r-1)%4 for k in a)
        count+=1
# Compare recurrence with direct state enumeration for m=1,..,10.
for m in range(1,11):
    expected=Counter({m+2:-1,m-2:-1})
    for j in range(m):
        expected[m-2-4*j]+=(-1)**j
    assert bracket(2,(1,)*m)=={k:v for k,v in expected.items() if v}
print(f"TWZ07: 12 RII, 6 RIII tangles, 3 named polynomials, {count} mirror/parity words, 10 recurrence checks PASS")
