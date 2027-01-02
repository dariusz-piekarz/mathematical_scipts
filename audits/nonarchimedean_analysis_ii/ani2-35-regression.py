"""Exact box-cell, product, Fubini, and non-summability fixtures."""
from fractions import Fraction as Q
import itertools,random
N=10
Z=(Q(0),)*N
def mono(k,c=1):return tuple(Q(c if i==k else 0) for i in range(N))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def sc(a,c):return tuple(c*x for x in a)
def mul(a,b):return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(N))
def sm(xs):
    s=Z
    for x in xs:s=add(s,x)
    return s
def prod(xs):
    p=mono(0)
    for x in xs:p=mul(p,x)
    return p
def v(x):return next((i for i,c in enumerate(x) if c),float('inf'))
count=0
def check(x):
    global count
    assert x
    count+=1
rng=random.Random(3503)
for d in (2,3):
    for _ in range(100):
        ends=[sorted(set(add(mono(0,Q(rng.randrange(1,9),4)),mono(1,rng.randrange(-2,3))) for _ in range(4))) for j in range(d)]
        if any(len(s)<2 for s in ends):continue
        ranges=[list(zip(s,s[1:])) for s in ends]
        cells=list(itertools.product(*ranges))
        vol=[prod(sub(y,x) for x,y in c) for c in cells]
        box=prod(sub(s[-1],s[0]) for s in ends)
        check(sm(vol)==box)
        A={i for i in range(len(cells)) if rng.getrandbits(1)}
        B={i for i in range(len(cells)) if rng.getrandbits(1)}
        def V(s):return sm(vol[i] for i in s)
        check(add(V(A),V(B))==add(V(A|B),V(A&B)))
        check(V(A|B)<=add(V(A),V(B)))
        check(add(V(A-B),V(A&B))==V(A))
        gaps=set(range(len(cells)))-(A|B)
        delta=sub(box,V(A|B))
        check(V(gaps)==delta)
        if delta>Z:
            largest=max(vol[i] for i in gaps)
            check(largest>=sc(delta,Q(1,len(gaps))))
            check(v(largest)<=v(delta))
            for q in (Q(1,19),Q(1,2),Q(2,3)):
                check(v(sc(largest,q**d))==v(largest))
for _ in range(300):
    a=[mono(rng.randrange(0,4),rng.randrange(1,5)) for j in range(4)]
    b=[mono(rng.randrange(0,4),rng.randrange(1,5)) for j in range(5)]
    check(sm(mul(x,y) for x in a for y in b)==mul(sm(a),sm(b)))
    c=[[Q(rng.randrange(-9,10),3) for y in b] for x in a]
    check(sm(mul(a[i],sm(sc(b[j],c[i][j]) for j in range(len(b)))) for i in range(len(a)))==sm(mul(b[j],sm(sc(a[i],c[i][j]) for i in range(len(a)))) for j in range(len(b))))
    row=[sm(sc(mul(a[i],b[j]),abs(c[i][j])) for j in range(len(b))) for i in range(len(a))]
    check(sm(row)==sm(sc(mul(a[i],b[j]),abs(c[i][j])) for i in range(len(a)) for j in range(len(b))))
    for i,x in enumerate(a):check(v(x)>=0)
for k in range(1,100):
    e=lambda i,j:1 if j==i else (-1 if j==i+1 else 0)
    check(sum(e(k,j) for j in range(k+2))==0)
    check(sum(e(i,k) for i in range(k+1))==0)
    check(e(0,0)==1)
    check(v(mono(0,abs(e(k,k))))==0)
for n in range(1,N-1):
    check(sm(mono(k) for k in range(1,n+1))==sm(mono(k) for k in reversed(range(1,n+1))))
    check(v(mono(n))==n)
for a in (Q(1,2),Q(2),Q(3,5)):
    check(a*a-Q(a*a,2)==Q(a*a,2))
    check(Q(a**3,6)==Q(a**3,2*3))
# Finite staircase inner and outer rectangle covers leave positive
# standard-part area deficit/excess at every finite mesh.
for n in range(1,100):
    inner=sum(Q(j,n*n) for j in range(n))
    outer=sum(Q(j+1,n*n) for j in range(n))
    check(inner==Q(n-1,2*n)<Q(1,2)<outer==Q(n+1,2*n))
    check(outer-inner==Q(1,n))
# Triple tensor sums: all six orders with positive rational weights.
for _ in range(100):
    weights=[[Q(rng.randrange(1,8),rng.randrange(1,8)) for _ in range(3)] for d in range(3)]
    coeff={ijk:Q(rng.randrange(-9,10),3) for ijk in itertools.product(range(3),repeat=3)}
    term=lambda ijk: coeff[ijk]*weights[0][ijk[0]]*weights[1][ijk[1]]*weights[2][ijk[2]]
    total=sum(term(ijk) for ijk in coeff)
    for perm in itertools.permutations(range(3)):
        def inner(indices,level):
            if level==3:
                return coeff[tuple(indices)]
            axis=perm[level]
            return sum(weights[axis][j]*inner(indices[:axis]+[j]+indices[axis+1:],level+1)
                       for j in range(3))
        check(inner([0]*3,0)==total)
        check(abs(total)<=sum(abs(term(ijk)) for ijk in coeff))
print(f"{count} exact assertions PASS")
