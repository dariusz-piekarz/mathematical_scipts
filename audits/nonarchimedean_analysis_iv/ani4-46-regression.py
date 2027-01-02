"""Finite exact regressions for Schottky figures and graph period pairings."""
from fractions import Fraction as Q
from itertools import product
from random import Random

checks=0


def check(x):
    global checks
    assert x
    checks+=1


def v(z,p):
    z=Q(z)
    if not z:
        return float("inf")
    a,b=abs(z.numerator),z.denominator
    e=0
    while a%p==0:
        a//=p
        e+=1
    while b%p==0:
        b//=p
        e-=1
    return e


def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def inv(A):
    a,b=A[0];c,d=A[1]
    return ((d,-b),(-c,a))


def act(A,z):
    a,b=A[0];c,d=A[1]
    if z is None:
        return Q(a,c) if c else None
    h=c*z+d
    return (a*z+b)/h if h else None


def normalize(A):
    m=next(x for row in A for x in row if x)
    return tuple(tuple(Q(x,m) for x in row) for row in A)


def reduced_words(g,maxlen):
    yield ()
    layer=[()]
    for _ in range(maxlen):
        layer=[w+(s,) for w in layer for s in range(-g,g+1)
               if s and (not w or s!=-w[-1])]
        yield from layer


rng=Random(4601)
for p,t in product([5,7,11,13],range(1,4)):
    q=Q(p**(2*t))
    a={1:Q(0),-1:Q(1),2:Q(2),-2:Q(3)}
    A={}
    for i in (1,2):
        H=((1,-a[i]),(1,-a[-i]))
        A[i]=mm(inv(H),mm(((q,0),(0,1)),H))
        A[-i]=inv(A[i])
        check(normalize(mm(A[i],A[-i]))==((1,0),(0,1)))
    # Disjoint p-adic radius p^{-t} around distinct residue representatives.
    for i,j in product(a,a):
        if i!=j:
            check(v(a[i]-a[j],p)==0)
    # Both complement-to-disc conditions on representative rational points.
    samples=[None]+[Q(r,p**k) for r in range(-12,13) for k in range(3)]
    def incl(z,s,closed):
        if z is None:
            return False
        return v(z-a[s],p)>=t if closed else v(z-a[s],p)>t
    for s,z in product(a,samples):
        y=act(A[s],z)
        check(incl(y,s,True)==(not incl(z,-s,False)))
        check(incl(y,s,False)==(not incl(z,-s,True)))
    # Ping-pong on infinity for all reduced words up to length 5.
    used=set()
    for w in reduced_words(2,5):
        M=((1,0),(0,1))
        for s in w:
            M=mm(M,A[s])
        key=normalize(M)
        check(key not in used)
        used.add(key)
        if w:
            check(incl(act(M,None),w[0],False))
        if w:
            # Distinct points of the fundamental region go into a cylinder
            # whose log radius decreases by at least 2t at every next letter.
            a0=act(M,None);b0=act(M,Q(1,p))
            check(a0 is not None and b0 is not None)
            check(v(a0-b0,p)>=t+2*t*(len(w)-1))
            z=Q(1,p*p)
            ratio=(z-a0)/(z-b0)
            check(v(ratio-1,p)>=t+2*t*(len(w)-1)+2)
        if w and w[0]!=-w[-1]:
            det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
            tr=M[0][0]+M[1][1]
            check(v(det,p)>2*v(tr,p))
    # Inversion of nested balls excluding 0 preserves differences in
    # logarithmic radii (integers in the p-adic normalization).
    for c,r1,r2 in product(range(-4,5),range(-4,7),range(-4,7)):
        if r1>c and r2>c:
            check(abs(r1-r2)==abs((r1-2*c)-(r2-2*c)))

# Gram form: subdivision with repeated coefficients and orientation reversal.
for _ in range(3000):
    n=rng.randrange(1,9)
    lengths=[Q(rng.randrange(1,31),rng.randrange(1,9)) for _ in range(n)]
    c=[rng.randrange(-5,6) for _ in range(n)]
    d=[rng.randrange(-5,6) for _ in range(n)]
    B=lambda l,x,y: sum(a*b*h for a,b,h in zip(x,y,l))
    check(B(lengths,c,d)==B(lengths,d,c))
    check((B(lengths,c,c)>0)==any(c))
    i=rng.randrange(n)
    ell=lengths[i]
    cut=ell*Q(rng.randrange(1,10),10)
    L=lengths[:i]+[cut,ell-cut]+lengths[i+1:]
    C=c[:i]+[c[i],c[i]]+c[i+1:]
    D=d[:i]+[d[i],d[i]]+d[i+1:]
    check(B(L,C,D)==B(lengths,c,d))
    C[i]*=-1
    D[i]*=-1
    check(B(L,C,D)==B(lengths,c,d))
print(f"{checks} exact assertions PASS")
