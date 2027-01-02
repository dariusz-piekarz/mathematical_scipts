"""Finite exact checks for weighted Laurent multiplication and module descent."""
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import product
import random

checks = 0
def ck(x):
    global checks
    assert x
    checks += 1

# Exponents for p^(a+b sqrt(2)); compare exactly, no floats.
def sign(x):
    a,b=x
    if a==0: return (b>0)-(b<0)
    if b==0: return (a>0)-(a<0)
    if (a>0)==(b>0): return (a>0)-(a<0)
    t=a*a-2*b*b
    return ((t>0)-(t<0)) * ((a>0)-(a<0))
def compare(x,y): return sign((x[0]-y[0],x[1]-y[1]))
def vp(x,p):
    def v(n):
        k=0
        while n%p==0: n//=p;k+=1
        return k
    return v(abs(x.numerator))-v(x.denominator)
def norm_exp(c,i,p): return (-vp(c,p),-i)
def dominant(f,p):
    return max(f,key=cmp_to_key(lambda i,j:compare(norm_exp(f[i],i,p),norm_exp(f[j],j,p))))
def mul(a,b):
    out={}
    for i,c in a.items():
        for j,d in b.items(): out[i+j]=out.get(i+j,0)+c*d
    return {i:c for i,c in out.items() if c}
random.seed(1404)
for p in (2,3,5,7):
    for _ in range(300):
        fs=[]
        for _ in range(2):
            f={i:Q(random.choice([1,-1,2,-2,3,-3]))*Q(p)**random.randint(-4,4)
               for i in random.sample(range(-6,7),random.randint(1,7))}
            t=dominant(f,p)
            for i,c in f.items():
                if i!=t: ck(compare(norm_exp(f[t],t,p),norm_exp(c,i,p))>0)
            fs.append(f)
        f,g=fs
        i,j=dominant(f,p),dominant(g,p)
        h=mul(f,g)
        ck(dominant(h,p)==i+j)
        a,b=norm_exp(f[i],i,p),norm_exp(g[j],j,p)
        ck(norm_exp(h[i+j],i+j,p)==(a[0]+b[0],a[1]+b[1]))
        if 0 in h: ck(compare(norm_exp(h[0],0,p),norm_exp(h[i+j],i+j,p))<=0)

# Coefficientwise projection along U^0; A-linear on finite polynomial models.
def plus(a,b): return {i:a.get(i,0)+b.get(i,0) for i in a.keys()|b.keys()}
def prod(a,b):
    h={}
    for (i,u),c in a.items():
        for (j,v),d in b.items(): h[i+j,u+v]=h.get((i+j,u+v),0)+c*d
    return h
def clean(a): return {i:c for i,c in a.items() if c}
def P(a): return clean({(i,u):c for (i,u),c in a.items() if u==0})
for _ in range(1000):
    a={(i,0):Q(random.randint(-6,6),random.randint(1,5)) for i in range(4)}
    b={(i,u):Q(random.randint(-6,6),random.randint(1,5)) for i,u in product(range(4),range(-2,3))}
    ck(P(a)==clean(a))
    ck(P(prod(a,b))==clean(prod(a,P(b))))
    # Two generators in A^2; projecting any representation gives an A-linear representation.
    n=[[{(i,0):Q(random.randint(-4,4)) for i in range(3)} for _ in range(2)] for _ in range(2)]
    coeff=[b,{(i,u):Q(random.randint(-4,4)) for i,u in product(range(3),range(-1,2))}]
    for j in range(2):
        x=plus(prod(coeff[0],n[0][j]),prod(coeff[1],n[1][j]))
        y=plus(prod(P(coeff[0]),n[0][j]),prod(P(coeff[1]),n[1][j]))
        ck(P(x)==clean(y))

# Explicit module graph over finite coefficient rings: lift last coordinate,
# subtract the chosen lift, and recover the kernel component.
for p in (2,3,5):
    m=p**3
    for _ in range(2000):
        c=random.randrange(m)
        u,v,w=(random.randrange(m) for _ in range(3))
        x=((c*v+p*u)%m,v)
        lift=(c*w%m,w)
        diff=((x[0]-lift[0])%m,(v-w)%m)
        k=((diff[0]-c*diff[1])%m,0)
        ck(k[0]%p==0)
        ck(((k[0]+c*diff[1]+lift[0])%m,(diff[1]+lift[1])%m)==x)
# Generator perturbation: inverse of I+C in finite p-power quotients.
for p in (2,3,5):
    m=p**4
    I=((1,0),(0,1))
    def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%m for j in range(2)) for i in range(2))
    def ma(A,B):return tuple(tuple((A[i][j]+B[i][j])%m for j in range(2)) for i in range(2))
    for _ in range(300):
        C=tuple(tuple(p*random.randrange(m//p) for j in range(2)) for i in range(2))
        D=tuple(tuple(-a%m for a in row) for row in C)
        P=I;V=I
        for k in range(1,4):
            P=mm(P,D);V=ma(V,P)
        U=ma(I,C)
        ck(mm(U,V)==I and mm(V,U)==I)
        ck(all((U[i][j]-I[i][j])%p==0 for i,j in product(range(2),repeat=2)))
print(f"{checks} exact assertions PASS")
