from fractions import Fraction as F
from math import factorial
from itertools import product

checks=0
def check(c):
    global checks
    assert c
    checks+=1

def vp(x,p):
    x=F(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator
    v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v

def W(n,q):
    s=0
    while n:n//=q;s+=n
    return s

# Every residue occurrence, denominator valuation, and scaled multiplier
# calculated independently counting congruences of individual digits.
for q in (2,3,4,5,7,8,9):
    for n in range(81):
        den=0
        for j in range(n):
            t=n-j
            while t%q==0:t//=q;den+=1
        check(den==W(n,q))
        for h in range(4):
            M=q**h
            d,r=divmod(n,M)
            for a in range(min(M,83)):
                ss=0
                lin=0
                for j in range(n):
                    t=0
                    while t<h and (a-j)%q**(t+1)==0:t+=1
                    ss+=t
                    lin+=t==h
                v=W(d,q)+ss-den
                check(v>=0)
                check(lin==d+(a<r))
                if a<r:check(v>=1)
                if a==r:check(v==0 and lin==d)
                if a>=r:check(lin==d)

# Exact operations in Q_p(sqrt(p)) with coefficients in Q.
def mul(x,y,p):
    a,b=x;c,d=y
    return a*c+p*b*d,a*d+b*c
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def inv(x,p):
    a,b=x;d=a*a-p*b*b
    return a/d,-b/d
def w(x,p):return min(2*vp(x[0],p),1+2*vp(x[1],p))
def node(n,p):
    A=B=0
    j=0
    while n:
        n,r=divmod(n,p)
        if j%2:A0=0;B+=r*p**(j//2)
        else:A+=r*p**(j//2)
        j+=1
    return F(A),F(B)
def polmul(a,b,p):
    c=[(F(0),F(0)) for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=add(c[i+j],mul(x,y,p))
    return c
def powerpi(n,p):
    return (F(p**(n//2)),F(0)) if n%2==0 else (F(0),F(p**(n//2)))

for p in (2,3,5):
    xs=[node(n,p) for n in range(45)]
    for n in range(25):
        den=(F(1),F(0))
        for j in range(n):den=mul(den,sub(xs[n],xs[j]),p)
        check(w(den,p)==W(n,p))
        for x in xs:
            num=(F(1),F(0))
            for j in range(n):num=mul(num,sub(x,xs[j]),p)
            val=mul(num,inv(den,p),p)
            check(w(val,p)>=0)
            if x in xs[:n]:check(val==(0,0))
            if x==xs[n]:check(val==(1,0))
        for h in range(3):
            M=p**h;d,r=divmod(n,M)
            for a in range(M):
                coeff=[(F(1),F(0))]
                for j in range(n):
                    coeff=polmul(coeff,[sub(xs[a],xs[j]),powerpi(h,p)],p)
                fac=mul(powerpi(W(d,p),p),inv(den,p),p)
                coeff=[mul(c,fac,p) for c in coeff]
                check(all(w(c,p)>=0 for c in coeff))
                degrees=[j for j,c in enumerate(coeff) if w(c,p)==0]
                check(not degrees or max(degrees)<=d)
                if a<r:check(not degrees)
                if a==r:check(max(degrees)==d)

# Independence of scaling via factorial over Q_p.
for p,d in product((2,3,5,7,11),range(151)):
    check(vp(factorial(d),p)==W(d,p))
print(f"{checks} exact checks PASS")
