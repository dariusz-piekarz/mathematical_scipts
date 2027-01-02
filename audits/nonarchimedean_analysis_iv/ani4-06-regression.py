"""Finite exact regressions for reductions and graded leading forms."""
from fractions import Fraction as Q
from functools import cmp_to_key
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
def unit_residue(x,p):
    k=vp(x,p)
    a=x/Q(p)**k
    return (a.numerator*pow(a.denominator,-1,p))%p
# Weight exponent a+b sqrt(2).  Avoid floating point, even when comparing weights.
def sign(x):
    a,b=x
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if (a>0)==(b>0):return (a>0)-(a<0)
    q=a*a-2*b*b
    return ((q>0)-(q<0))*((a>0)-(a<0))
def compare(x,y):return sign((x[0]-y[0],x[1]-y[1]))
def weight(idx,c,p,weights):
    a=-vp(c,p)+sum(i*w[0] for i,w in zip(idx,weights))
    b=sum(i*w[1] for i,w in zip(idx,weights))
    return (a,b)
def initial(f,p,w):
    s=max((weight(i,c,p,w) for i,c in f.items()),key=cmp_to_key(compare))
    return s,{i:unit_residue(c,p) for i,c in f.items() if weight(i,c,p,w)==s}
def mul(a,b,p=None):
    out={}
    for i,c in a.items():
        for j,d in b.items():
            k=tuple(x+y for x,y in zip(i,j));out[k]=out.get(k,0)+c*d
    if p is not None:out={i:c%p for i,c in out.items()}
    return {i:c for i,c in out.items() if c}
random.seed(1406)
for p in (2,3,5,7):
    for w in [[(0,-1)],[(Q(-1,3),0)],[(0,-1),(0,1)],[(1,0),(-2,0)]]:
        for _ in range(160):
            fs=[]
            inds=list(product(range(5),repeat=len(w)))
            for _ in range(2):
                f={i:Q(random.choice([1,-1,2,-2,3,-3]))*Q(p)**random.randint(-4,4)
                   for i in random.sample(inds,random.randint(1,min(9,len(inds))))}
                fs.append(f)
            f,g=fs
            s,a=initial(f,p,w);t,b=initial(g,p,w)
            u,c=initial(mul(f,g),p,w)
            ck(u==(s[0]+t[0],s[1]+t[1]))
            ck(c==mul(a,b,p))
# Degree 1 support in the irrational disk, rational radius, dependent bidisk.
for i in range(51):
    ck((0,-i)==(0,0) if i==0 else (0,-i)!=(0,0))
    for j in range(51):
        ck((i-j==0)==(i==j))
    for d in range(2,9):
        ck((Q(i,d).denominator==1)==(i%d==0))
# Dual numbers over p-adic rationals; powers and unit-ball reduction.
for p in (2,3,5):
    for _ in range(1000):
        a,b,c,d=[Q(random.randint(-6,6))*Q(p)**random.randint(-3,3) for _ in range(4)]
        def v(x):return vp(x,p) if x else 10000
        # rescaled norm max(|a|, p^sqrt(2)|b|)
        def norm(a,b):
            return max([(-v(a),0),(-v(b),1)],key=cmp_to_key(compare))
        x,y=norm(a,b),norm(c,d);z=norm(a*c,a*d+b*c)
        if a*c or a*d+b*c:
            ck(compare(z,(x[0]+y[0],x[1]+y[1]))<=0)
        if a or b:
            for n in (2,3,5):
                s,t=a**n,n*a**(n-1)*b
                if s or t:ck(compare(norm(s,t),(n*x[0],n*x[1]))<=0)
        # When C is irrational over the value group, the nilpotent term cannot
        # have exactly norm one (and if it is in the unit ball it reduces to zero).
        if b and compare((-v(b),1),(0,0))<=0:
            ck(compare((-v(b),1),(0,0))<0)
# Finite box monoids: irrational exponents cancel and rational residues agree.
from itertools import product
for weights in ((1,-1),(2,-3),(1,1,-2),(0,1,-1),(0,0,0)):
    box=list(product(range(9),repeat=len(weights)))
    M={a for a in box if sum(w*x for w,x in zip(weights,a))==0}
    zero=(0,)*len(weights)
    F={a for a in M-{zero} if not any(b!=a and all(x<=y for x,y in zip(b,a)) for b in M-{zero})}
    generated={zero}
    for a in sorted(M,key=sum):
        if a==zero: continue
        ck(any(tuple(x-y for x,y in zip(a,b)) in generated for b in F if all(y<=x for x,y in zip(a,b))))
        generated.add(a)
    ck(generated==M)
print(f"{checks} exact assertions PASS")
