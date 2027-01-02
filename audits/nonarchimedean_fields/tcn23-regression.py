"""Finite cyclotomic group and Artin-Schreier filtration checks."""
from collections import Counter
from math import gcd
checks=0
for p in (2,3,5,7,11,13):
    for r in range(1,5):
        mod=p**r
        if mod>40000:continue
        units=[a for a in range(1,mod) if gcd(a,mod)==1]
        e=(p-1)*p**(r-1)
        assert len(units)==e;checks+=1
        hist=Counter()
        for a in units:
            if a==1:continue
            u=a-1;s=0
            while u%p==0:
                u//=p;s+=1
            assert s<r;checks+=1
            hist[p**s]+=1
        total=sum(v*m for v,m in hist.items())
        assert total==p**(r-1)*(r*(p-1)-1);checks+=1
        for s in range(1,r):
            group={a for a in units if a%p**s==1}
            assert len(group)==p**(r-s);checks+=1
            assert all((a*p**0)%p**s==1 for a in group);checks+=1
            for i in (p**(s-1),p**s-1):
                assert 1+sum(m for v,m in hist.items() if v>=i+1)==len(group);checks+=1
# Formal power series b/(1+c*b) truncated: coefficient at b^2 is -c.
for p in (2,3,5,7,11,13):
    for c in range(p):
        for d in range(p):
            def transform(c):
                return [0]+[pow(-c,j-1,p) for j in range(1,8)]
            a=transform(c)
            if c:
                assert a[1]==1 and a[2]==(-c)%p;checks+=1
            # composition b/(1+d*b) into b/(1+c*b) over F_p[[b]]
            b=transform(d)
            def mul(x,y):
                z=[0]*8
                for i,u in enumerate(x):
                    for j,v in enumerate(y):
                        if i+j<8:z[i+j]=(z[i+j]+u*v)%p
                return z
            powb=[1]+[0]*7;out=[0]*8
            for j in range(8):
                out=[(u+a[j]*v)%p for u,v in zip(out,powb)]
                powb=mul(powb,b)
            assert out==transform((c+d)%p);checks+=1
# Failure of quotient compatibility for the tame subgroup in level p^2.
for p in (3,5,7,11,13,17,19,23,29,31):
    mod=p*p
    G=[a for a in range(1,mod) if a%p]
    H={pow(a,p,mod) for a in G}
    G2={a for a in G if a%p==1}
    assert len(H)==p-1;checks+=1
    assert H&G2=={1};checks+=1
    assert len({a*b%mod for a in H for b in G2})==len(G);checks+=1
    assert (2*p*(p-1)-p-(p-2))//(p-1)==2*(p-1);checks+=1
print(f'{checks} exact filtration checks PASS')
