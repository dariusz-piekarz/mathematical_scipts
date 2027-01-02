"""Finite models for cover pullback/refinement, compatibility and gluing."""
import random
from fractions import Fraction as Q
checks=0
def ck(v):
    global checks
    assert v
    checks+=1
random.seed(1412)
for _ in range(3500):
    X=set(range(random.randint(1,10)))
    Y=set(range(random.randint(1,12)))
    f={y:random.choice(list(X)) for y in Y}
    U=set(random.sample(list(X),random.randint(0,len(X))))
    parts=[set() for _ in range(random.randint(1,5))]
    for x in U:
        parts[random.randrange(len(parts))].add(x)
        if random.randrange(2):parts[random.randrange(len(parts))].add(x)
    inv=lambda S:{y for y in Y if f[y] in S}
    ck(set.union(*parts)==U)
    ck(set.union(*(inv(a) for a in parts))==inv(U))
    V=set(random.sample(list(X),random.randint(0,len(X))))
    ck(set.union(*(a&V for a in parts))==U&V)
    # A two-stage cover and its common refinement.
    refin=[]
    for a in parts:
        a1={x for x in a if random.randrange(2)};a2=a-a1
        refin += [a1,a2]
    ck(set.union(*refin)==U)
    ck(all(any(b<=a for a in parts) for b in refin))
    ck(set.union(*(a&b for a in parts for b in refin))==U)

    # Finite discrete sheaf of functions valued in F_5.
    values={x:random.randrange(5) for x in U}
    local=[{x:values[x] for x in a} for a in parts]
    for i,a in enumerate(parts):
        for j,b in enumerate(parts):
            ck(all(local[i][x]==local[j][x] for x in a&b))
    glued={}
    for s in local:
        for x,v in s.items():
            if x in glued:ck(glued[x]==v)
            glued[x]=v
    ck(glued==values)
    refined_sections=[{x:values[x] for x in b} for b in refin]
    z={}
    for sec in refined_sections:z.update(sec)
    ck(z==glued)
    # compatibility is necessary: if two covering members have a common
    # point, perturbing one local value prevents existence of a glued function.
    overlap=next(((i,j,next(iter(a&b))) for i,a in enumerate(parts)
                   for j,b in enumerate(parts) if i<j and a&b),None)
    if overlap:
        i,j,x=overlap
        local[i][x]=(local[i][x]+1)%5
        ck(local[i][x]!=local[j][x])
# Approximating a strict threshold by powers of a uniformizer: finite norms.
for p in (2,3,5,7):
    for k in range(2,25):
        b=Q(1,p)**k
        for e in range(k+1,k+15):
            # p^{-e}<p^{-k}; can choose an intermediate realizable rational exponent.
            h=Q(k+e,2)
            ck(Q(k)<h<Q(e))
            ck(Q(1,p)**e<b)
# For any finite family of radii below 1, expressed as p^{-a_i},
# a realizable radius p^{-a} lies strictly between their maximum and 1.
for p in (2,3,5,7):
    for _ in range(500):
        a=[Q(random.randint(1,100),random.randint(1,100)) for j in range(random.randint(1,10))]
        t=min(a)/2
        ck(t>0)
        ck(all(t<v for v in a))
        # Radius p^{-t}: clears the exponent denominator in the value group.
        ck((t*t.denominator).denominator==1)
print(f"{checks} exact assertions PASS")
