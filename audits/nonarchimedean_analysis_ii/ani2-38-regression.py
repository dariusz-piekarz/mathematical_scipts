"""Finite residue-tree and exact rational exponent checks of Hahn/Puiseux content."""
from fractions import Fraction as Q
import itertools,random
rng=random.Random(3801)
count=0
def check(x):
    global count
    assert x
    count+=1
# A finite q-ary tree, exact Haar masses on every clopen atom.
for q in range(2,6):
    depth=5
    leaves=set(itertools.product(range(q),repeat=depth))
    def ball(word):return {x for x in leaves if x[:len(word)]==word}
    def mass(word):return Q(1,q**len(word))
    for k in range(depth):
        w=tuple(rng.randrange(q) for _ in range(k))
        children=[w+(j,) for j in range(q)]
        check(set.union(*(ball(x) for x in children))==ball(w))
        check(sum(mass(x) for x in children)==mass(w))
    # Arbitrary laminar finite trees: atom masses and cumulative expansion.
    for _ in range(180):
        words=set()
        for j in range(12):
            k=rng.randrange(depth+1)
            words.add(tuple(rng.randrange(q) for _ in range(k)))
        words=sorted(words,key=len)
        B={w:ball(w) for w in words}
        children={w:[v for v in words if len(v)>len(w) and v[:len(w)]==w and not any(len(w)<len(z)<len(v) and v[:len(z)]==z and z[:len(w)]==w for z in words)] for w in words}
        atoms={w:B[w]-set().union(*(B[x] for x in children[w])) for w in words}
        c={w:rng.randrange(-4,5) for w in words}
        for w in words:
            check(Q(len(atoms[w]),q**depth)==mass(w)-sum(mass(x) for x in children[w]))
        lhs=sum(c[w]*mass(w) for w in words)
        rhs=sum(sum(c[x] for x in words if w[:len(x)]==x)*Q(len(atoms[w]),q**depth) for w in words)
        check(lhs==rhs)
        for a,b in itertools.combinations(words,2):
            check(not atoms[a]&atoms[b])
# Finite-index relation in characteristic p and nontrivial unit comparison.
for q in (2,3,4,5,8,9):
    for n in range(-10,10):
        check(Q(q)**(-n)==q*Q(q)**(-n-1))
        for p in (2,3,5,7):
            if q%p:check(q*pow(q,-1,p)%p==1)
            else:check(q*1%p==0)
# Rational levels in dense group: construct many inequivalent monomials
# in any interval [gamma,delta), irrespective of residue cardinality.
for a,b in itertools.combinations([Q(i,7) for i in range(-10,11)],2):
    vals=[a+(b-a)*Q(j,17) for j in range(17)]
    check(len(set(vals))==17)
    check(all(a<=x<b for x in vals))
# Puiseux denominators in positive length sequence with distinct primes.
ps=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
gammas=[Q(n)+Q(1,p) for n,p in enumerate(ps,1)]
check(all(x<y for x,y in zip(gammas,gammas[1:])))
check([x.denominator for x in gammas]==ps)
for n in range(1,len(ps)):
    common=1
    for p in ps[:n]:common*=p
    check((gammas[n]*common).denominator>1)
print(f"{count} exact assertions PASS")
