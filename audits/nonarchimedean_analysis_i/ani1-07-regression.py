"""Finite exact arithmetic regressions, not proofs of differentiability."""
from fractions import Fraction as Q
from itertools import product
def absp(x,p):
    x=Q(x)
    if not x:return Q(0)
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return Q(p)**(-k)
def widen_digits(x,p):
    res,i=0,0
    while x:
        x,a=divmod(x,p)
        res+=a*p**(2*i)
        i+=1
    return res
count=0
for p in (2,3,5,7):
    for x,y in product(range(min(p**3,60)),repeat=2):
        X,Y=widen_digits(x,p),widen_digits(y,p)
        assert absp(X-Y,p)==absp(x-y,p)**2
        if x!=y:assert absp(Q(X-Y,x-y),p)==absp(x-y,p)
        count+=1
    def G(x):
        for n in range(2,12):
            if (x-p**n)%p**(3*n)==0:return p**(2*n-1)
        return 0
    def H(x):
        for n in range(2,12):
            if (x-p**n)%p**(3*n)==0:return x-p**n
        return 0
    for n in range(2,10):
        x,y=p**n,p**n+p**(3*n-1)
        assert absp(x,p)==absp(y,p)==Q(p)**(-n)
        assert G(x)==p**(2*n-1) and G(y)==0
        assert Q(G(x)-G(y),x-y)==-Q(p)**(-n)
        count+=3
        for k in (-2,-1,0,1,2):
            z=x+k*p**(3*n)
            assert absp(z,p)==Q(p)**(-n)
            assert absp(Q(G(z),z),p)<=p*absp(z,p)
            assert absp(Q(H(z),z),p)<=absp(z,p)**2
            assert G(z)==G(x) and H(z)==z-x
            count+=4
        for k in (1,2,3):
            z=x+p**(3*n+k)
            assert Q(H(z)-H(x),z-x)==1
            assert Q(G(z)-G(x),z-x)==0
            count+=2
    for a,h in product(range(-4,5),[p**n for n in range(1,7)]):
        f=lambda x:x**3-p*x
        q=Q(f(a+h)-f(a),h)
        assert q==3*a*a-p+3*a*h+h*h
        assert absp(q-(3*a*a-p),p)<=max(absp(3*a*h,p),absp(h*h,p))
        count+=2
    for n in range(1,8):
        h=p**n
        assert absp(Q(Q(1,1+h)-1,h)+1,p)==absp(h,p)
        count+=1
for u,v in product(range(-12,13,4),repeat=2):
    x,y=1+u,1+v
    assert absp(x*x-y*y,2)==absp(x-y,2)/2
    count+=1
print(count,'exact cases PASS')
