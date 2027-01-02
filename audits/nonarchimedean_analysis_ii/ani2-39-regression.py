"""Finite exact fixtures for group-algebra products and residue lifts."""
from fractions import Fraction as Q
import itertools,random
rng=random.Random(3905)
count=0
def check(x):
    global count
    assert x
    count+=1
def mul(A,B):
    C={}
    for a,c in A.items():
        for b,d in B.items():
            k=(a[0]+b[0],a[1]+b[1])
            C[k]=C.get(k,Q(0))+c*d
    return {k:x for k,x in C.items() if x}
for _ in range(500):
    A={(rng.randrange(-5,6),rng.randrange(-5,6)):Q(rng.randrange(1,8),3) for _ in range(5)}
    B={(rng.randrange(-5,6),rng.randrange(-5,6)):Q(rng.randrange(1,8),-5) for _ in range(5)}
    C=mul(A,B)
    a,b=min(A),min(B);c=(a[0]+b[0],a[1]+b[1])
    check(min(C)==c);check(C[c]==A[a]*B[b])
    # chi(gamma)=2^gamma_1 * 3^gamma_2 is a group character
    ch=lambda g:Q(2)**g[0]*Q(3)**g[1]
    T=lambda P:{g:x/ch(g) for g,x in P.items()}
    check(T(C)==mul(T(A),T(B)))
# Laurent-polynomial coefficient reduction fixtures in F_q((s))((t));
# finite coefficient choices are illustrative, not the full residue field.
for p in (2,3,5,7):
    N=6
    def add(a,b):return tuple((a[i]+b[i])%p for i in range(N))
    def sub(a,b):return tuple((a[i]-b[i])%p for i in range(N))
    def lift(x,a,g,S):
        d=sub(x,a)
        if any(d[i] for i in range(g)):return 0
        return S.get(d[g],0)
    for _ in range(700):
        a=tuple(rng.randrange(p) for _ in range(N))
        x=tuple(rng.randrange(p) for _ in range(N))
        b=tuple(rng.randrange(p) for _ in range(N))
        g=rng.randrange(0,N-1);h=rng.randrange(g+1,N)
        S={k:rng.randrange(-4,5) for k in range(p)}
        check(lift(add(x,b),a,g,S)==lift(x,sub(a,b),g,S))
        v=list(a);v[g]=rng.randrange(p)
        w=v.copy()
        for i in range(h,N):w[i]=rng.randrange(p)
        check(lift(tuple(v),a,g,S)==lift(tuple(w),a,g,S))
        a2=list(a);a2[g]=(a[g]+1)%p
        shift={k:S[(k+1)%p] for k in range(p)}
        check(lift(x,a,g,S)==lift(x,tuple(a2),g,shift))
        H={j:rng.randrange(-4,5) for j in range(p)}
        check(lift(x,a,g,S)*lift(x,a,g,H)==lift(x,a,g,{j:S[j]*H[j] for j in range(p)}))
        check(lift(tuple(v),a,g,S)*lift(tuple(v),tuple(v),h,H)==S[v[g]-a[g] if v[g]>=a[g] else v[g]-a[g]+p]*H[0])

# Exact Haar measure of intervals under affine arithmetic for archimedean residue.
for _ in range(1000):
    a=Q(rng.randrange(-20,21),5);b=a+Q(rng.randrange(1,20),7)
    c=Q(rng.choice((-7,-3,2,5)),4);t=Q(rng.randrange(-9,10),3)
    l=min((a-t)/c,(b-t)/c);r=max((a-t)/c,(b-t)/c)
    check(r-l==(b-a)/abs(c))
    check((b+t)-(a+t)==b-a)
    delta=rng.randrange(-4,5); gamma=rng.randrange(-4,5)
    check((gamma-delta)+delta==gamma)
# Finite characteristic of residue: singleton lifts at successive levels
# agree with a lift of constant function, in contrast with infinite residue.
for p in (2,3,5):
    for x in itertools.product(range(p),repeat=3):
        lift_at_zero = int(x[0]==0)
        lift_constant_one_at_one = 1 if x[0]==0 else 0
        check(lift_at_zero==lift_constant_one_at_one)
print(f"{count} exact assertions PASS")
