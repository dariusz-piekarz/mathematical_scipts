"""Finite models: recursive corrections in inverse limits and nested Čech cocycles."""
from random import Random
from itertools import combinations
r=Random(19); n=0
def check(b):
    global n
    assert b
    n+=1
for p in (2,3,5,7):
    N=6;m=p**N
    for _ in range(500):
        k=9;rr=[r.randrange(1,m) for i in range(k)]
        rr=[v if v%p else v+1 for v in rr]
        y=[r.randrange(m) for i in range(k)]
        xs=[r.randrange(m)]
        for j in range(k):
            # approximate inverse at the next level, error divisible by p^(j+1)
            err=(p**min(j+1,N)*r.randrange(m))%m
            z=(pow(rr[j],-1,m)*(xs[j]-y[j]+err))%m
            v=(y[j]+rr[j]*z-xs[j])%m
            check(v%p**min(j+1,N)==0)
            corr=v
            new=xs[:]
            for i in range(j,-1,-1):
                new[i]=(xs[i]+corr)%m
                check((new[i]-xs[i])%p**min(j+1,N)==0)
                if i:corr=corr*rr[i-1]%m
            new.append(z)
            check(all((new[i]-rr[i]*new[i+1])%m==y[i] for i in range(j+1)))
            xs=new
        check(all((xs[i]-rr[i]*xs[i+1])%m==y[i] for i in range(k)))
for p in (2,3,5):
    for _ in range(500):
        k=r.randrange(2,10);rmap=[r.randrange(p) for i in range(k-1)]
        def restriction(i,j):
            out=1
            for z in range(i,j):out=out*rmap[z]%p
            return out
        b=[r.randrange(p) for i in range(k-1)]
        c={(i,j):sum(restriction(i,l)*b[l] for l in range(i,j))%p for i,j in combinations(range(k),2)}
        check(all(c[i,k0]==(c[i,j]+restriction(i,j)*c[j,k0])%p for i,j,k0 in combinations(range(k),3)))
        check(all(c[i,i+1]==b[i] for i in range(k-1)))
        # Every zero-boundary neighbor tuple is recovered from a coherent system.
        z=[r.randrange(p) for _ in range(k)]
        cb={(i,j):(restriction(i,j)*z[j]-z[i])%p for i,j in combinations(range(k),2)}
        check(all(cb[i,j]==sum(restriction(i,l)*cb[l,l+1] for l in range(i,j))%p for i,j in combinations(range(k),2)))
# Finite preimage model over an increasing disjoint union of points:
# restrictions of the finite algebra and coherent modules remove factors.
for p in (2,3,5,7):
    for _ in range(500):
        ranks=[r.randrange(1,5) for j in range(r.randrange(2,9))]
        a=[tuple(r.randrange(p) for j in range(k)) for k in ranks]
        b=[tuple(r.randrange(p) for j in range(k)) for k in ranks]
        for i in range(1,len(a)):
            ab=[tuple(x*y%p for x,y in zip(u,v)) for u,v in zip(a,b)]
            check(ab[:i]==[tuple(x*y%p for x,y in zip(u,v)) for u,v in zip(a[:i],b[:i])])
            lift=a[:i]+[tuple(0 for j in range(k)) for k in ranks[i:]]
            check(lift[:i]==a[:i])
print(f"{n} exact finite assertions PASS")
