"""Finite exact regressions for the graded Hilbert degree criterion."""
from itertools import product
from math import comb
checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
def comps(n,r):
    if r==0:
        if n==0:yield ()
        return
    if r==1:
        yield (n,)
        return
    for i in range(n+1):
        for tail in comps(n-i,r-1):
            yield (i,*tail)
def binom_dim(n,d):
    if d==0:return int(n==0)
    return 0 if n<0 else comb(n+d-1,d-1)
def diffs(v):
    return [b-a for a,b in zip(v,v[1:])]
for r in range(1,5):
    for bounded in range(r+1):
        d=r-bounded
        for powers in product(range(1,4),repeat=bounded):
            h=[]
            for n in range(24):
                direct=sum(all(a[i]<powers[i] for i in range(bounded))
                           for a in comps(n,r))
                convolution=sum(binom_dim(n-sum(v),d)
                                for v in product(*(range(p) for p in powers)))
                check(direct==convolution)
                h.append(direct)
            if d==0:
                check(not any(h[sum(p-1 for p in powers)+1:]))
            else:
                tail=h[sum(p-1 for p in powers):]
                for i in range(d-1):tail=diffs(tail)
                check(len(set(tail))==1 and tail[0]>0)
                check(not any(diffs(tail)))
# The quotient by xy has dimensions 1,2,2,..., and its pole order is one.
for n in range(100):
    check(sum(a==0 or b==0 for a,b in comps(n,2))==(1 if n==0 else 2))
print(f'AP-13 supplement: {checks} exact checks PASS')
