"""Finite exact checks and numerical EM regression; not a proof substitute."""
from fractions import Fraction as F
from itertools import product
from math import isclose

count = 0
def check(a, b):
    global count
    assert a == b, (a, b)
    count += 1

for p0,p1,q0,q1 in product((F(1,4),F(1,2),F(3,4)), repeat=4):
    pi=(p0,p1); m=(q0,q1)
    atoms = [(x,y,r,F(1,2)*(m[x] if y else 1-m[x])*(pi[x] if r else 1-pi[x]))
             for x,y,r in product(range(2),repeat=3)]
    def E(fun): return sum(w*fun(x,y,r) for x,y,r,w in atoms)
    theta=E(lambda x,y,r:y)
    er=E(lambda x,y,r:r)
    check(E(lambda x,y,r:r*y)/er-theta,
          ((pi[0]*m[0]+pi[1]*m[1])/2-er*theta)/er)
    check(E(lambda x,y,r:r*y/pi[x]),theta)
    imp=lambda x,y,r:r*y+(1-r)*m[x]
    check(E(imp),theta)
    check(E(lambda x,y,r:(imp(x,y,r)-theta)**2),
          sum((m[x]-theta)**2+pi[x]*m[x]*(1-m[x]) for x in range(2))/2)
    eff=lambda x,y,r:m[x]-theta+r*(y-m[x])/pi[x]
    v=E(lambda x,y,r:eff(x,y,r)**2)
    check(v,sum((m[x]-theta)**2+m[x]*(1-m[x])/pi[x] for x in range(2))/2)
    check(E(lambda x,y,r:(r*y/pi[x]-theta)**2)-v,
          sum((1-pi[x])/pi[x]*m[x]**2 for x in range(2))/2)
    check(E(lambda x,y,r:(r*(y-theta)/pi[x])**2)-v,
          sum((1-pi[x])/pi[x]*(m[x]-theta)**2 for x in range(2))/2)
    for a,b in product((F(1,4),F(1,2),F(3,4)),repeat=2):
        pt=(a,b); mt=(b,a)
        check(E(lambda x,y,r:mt[x]+r*(y-mt[x])/pt[x])-theta,
              sum((pt[x]-pi[x])*(mt[x]-m[x])/pt[x] for x in range(2))/2)
        check(E(lambda x,y,r:mt[x]+r*(y-mt[x])/pi[x]),theta)
        check(E(lambda x,y,r:m[x]+r*(y-m[x])/pt[x]),theta)
    for x in range(2):
        check(sum(w for xx,y,r,w in atoms if xx==x and r==0),F(1,2)*(1-pi[x]))
    for c in (F(0),F(1,2),F(1)):
        check(E(lambda x,y,r:r*y+(1-r)*c),E(lambda x,y,r:r*y)+(1-er)*c)

# MI: posterior conditional means 0,2, conditional variances 1,3; iid binary masks.
means=(F(0),F(2)); var=(F(1),F(3))
for M in range(2,7):
    eu=eb=em=F(0)
    for vals in product(range(2),repeat=M):
        mu=sum(means[i] for i in vals)/M
        u=sum(var[i] for i in vals)/M
        b=sum((means[i]-mu)**2 for i in vals)/(M-1)
        w=F(1,2**M)
        eu+=w*u; eb+=w*b; em+=w*(mu-1)**2
    check(eu+eb,F(3)); check(eb/M,em)
for pis in product((F(1,4),F(1,2),F(3,4)),repeat=4):
    for y in (F(-1),F(2)):
        prob=F(1)
        for p in pis: prob*=p
        check(prob*y/prob,y)

# EM normal with known variance; monotone log likelihood and geometric errors.
num=0
for k in range(1,10):
    for m in range(10):
        n=k+m; obs=[float(i) for i in range(k)]; avg=sum(obs)/k
        for start in (-17.,0.,12.):
            t=start
            for _ in range(24):
                new=(sum(obs)+m*t)/n
                assert sum((x-new)**2 for x in obs)<=sum((x-t)**2 for x in obs)+1e-10
                assert isclose(new-avg,(m/n)*(t-avg),abs_tol=1e-12)
                num+=2
                t=new
print(f"RP4-38: {count} exact + {num} numerical controls PASS")
