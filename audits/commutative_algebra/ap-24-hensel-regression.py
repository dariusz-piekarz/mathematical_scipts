"""Finite exact arithmetic checks for the examples and lifting constructions."""
from itertools import product
from math import gcd

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1

# Every simple residue root of monic quadratics has a unique compatible lift.
for p in (2,3,5,7):
    for c,b in product(range(p*p),repeat=2):
        roots=[a for a in range(p) if (a*a+b*a+c)%p==0 and (2*a+b)%p!=0]
        for a in roots:
            root=a
            mod=p
            for n in (2,3):
                newmod=p**n
                cand=[root+mod*j for j in range(p)
                      if ((root+mod*j)**2+b*(root+mod*j)+c)%newmod==0]
                check(len(cand)==1)
                # Newton correction mod p^(n-1) -> mod p^n.
                err=root*root+b*root+c
                corr=-(err//mod)*pow(2*root+b,-1,p)%p
                check(cand[0]==root+mod*corr)
                root=cand[0];mod=newmod
# Compare factorization lifting linear systems directly over finite fields.
for p in (2,3,5,7):
    for a,b in product(range(p),repeat=2):
        if a==b:continue
        images={((u+v)%p,(-b*u-a*v)%p) for u,v in product(range(p),repeat=2)}
        check(len(images)==p*p)
        for u,v in product(range(p),repeat=2):
            A=a+p*u; B=b+p*v; mod=p*p
            coeff=(-(A+B)%mod,A*B%mod)
            possibilities=[(a+p*x,b+p*y) for x,y in product(range(p),repeat=2)
                           if (-(a+p*x+b+p*y)%mod,(a+p*x)*(b+p*y)%mod)==coeff]
            check(possibilities==[(A,B)])
# Idempotents in products of finite local rings lift from residue fields uniquely.
for p,q,n,m in ((2,3,4,3),(3,3,3,2),(5,7,2,2)):
    M,N=p**n,q**m
    ids=[(x,y) for x,y in product(range(M),range(N))
         if (x*x-x)%M==0 and (y*y-y)%N==0]
    check(set(ids)==set(product((0,1),repeat=2)))
    check(len({(x%p,y%q) for x,y in ids})==4)
# Concrete examples in the text.
check((10*10-2)%49==0 and 10%7==3)
check((39*39-2)%49==0 and 39%7==4)
check(gcd(10-39,49)==1)
# F_4 = F_2[T]/(T^2+T+1), binary coefficient encodings.
def mul4(x,y):
    z=0
    for i in range(2):
        if y>>i&1:z^=x<<i
    if z&4:z^=7
    return z
for x in (1,2,3):
    check(any(mul4(x,y)==1 for y in (1,2,3)))
check(mul4(2,2)^2^1==0)
print(f"AP-24: {checks} exact checks PASS")
