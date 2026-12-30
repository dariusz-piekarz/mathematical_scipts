"""Exact rational tests of Herbrand functions in finite cyclotomic group examples."""
from fractions import Fraction as F
from collections import Counter
checks=0
def i_value(a,p,r):
    if a==1:return None
    s=0;z=a-1
    while z%p==0:
        s+=1;z//=p
    return p**s
def level(vals,t):
    return {a for a,j in vals.items() if j is None or j-1>=t}
def phi(vals,t):
    if t<=0:return t
    g0=sum(j is None or j>=1 for j in vals.values())
    return sum(t if j is None else min(t,max(F(0),j-1)) for j in vals.values())/g0
for p in (2,3,5,7,11):
    for r in range(1,4):
        M=p**r
        if M>1500:continue
        G={a:i_value(a,p,r) for a in range(1,M) if a%p}
        families=[{1},set(G),{pow(a,p**(r-1),M) for a in G}]
        families += [{a for a in G if a%p**s==1} for s in range(1,r+1)]
        for H in {frozenset(H) for H in families}:
            hvals={h:G[h] for h in H}
            coset={}
            members={}
            for a in G:
                if a in coset:continue
                C={a*h%M for h in H}
                label=min(C)
                members[label]=C
                coset.update({c:label for c in C})
            Q={}
            for label,C in members.items():
                if 1 in C:Q[label]=None
                else:
                    z=F(sum(G[a] for a in C),len(H))
                    assert z.denominator==1;checks+=1
                    Q[label]=z
            tests={F(-1),F(-1,2),F(0),F(1,2),F(1),F(2),F(p**(r-1))}
            for s in range(1,r):
                tests.update([F(p**s-1),F(p**s-1,1)+F(1,2)])
                assert phi(G,F(p**s-1))==s;checks+=1
            for t in tests:
                ht=phi(hvals,t)
                gt=level(G,t)
                assert {coset[a] for a in gt}==level(Q,ht);checks+=1
                assert phi(G,t)==phi(Q,ht);checks+=1
                assert level(hvals,t)==set(H)&gt;checks+=1
print(f'{checks} exact Herbrand and quotient checks PASS')
