"""Finite exact models for rational inequalities, perturbations and localization."""
from fractions import Fraction as Q
import random

checks=0
def ck(v):
    global checks
    assert v
    checks+=1
random.seed(1410)
# Rational intersection: finite models of nonnegative point norms;
# at least one entry in each tuple is nonzero (unit ideal condition).
for p in (2,3,5,7):
    vals=[Q(0)]+[Q(p)**i for i in range(-4,5)]
    for _ in range(4000):
        a,b=[random.choices(vals,k=random.randint(2,5)) for _ in range(2)]
        if not any(a) or not any(b):continue
        g,f=a[0],a[1:];k,h=b[0],b[1:]
        r=[Q(p)**random.randint(-2,2) for _ in f]
        s=[Q(p)**random.randint(-2,2) for _ in h]
        x=all(v<=t*g for v,t in zip(f,r))
        y=all(v<=t*k for v,t in zip(h,s))
        z=(all(v*k<=t*g*k for v,t in zip(f,r))
           and all(v*g<=t*g*k for v,t in zip(h,s))
           and all(v*w<=t*u*g*k for v,t in zip(f,r) for w,u in zip(h,s)))
        ck(z==(x and y))
        if z:ck(g*k>0)
        ck(any(v==max(a) for v in a))
# Unit ideal and inverse denominator calculated in finite fields.
for p in (3,5,7,11,13):
    for _ in range(1000):
        g=random.randrange(1,p)
        u=[random.randrange(p) for _ in range(4)]
        f=[g*v%p for v in u]
        c_tail=[random.randrange(p) for _ in u]
        c0=(1-sum(c*v for c,v in zip(c_tail,f)))*pow(g,-1,p)%p
        inv=(c0+sum(c*v for c,v in zip(c_tail,u)))%p
        ck(sum(c*v for c,v in zip(c_tail,f))%p==(1-c0*g)%p)
        ck(g*inv%p==1)
        ck(all(inv*v%p==w for v,w in zip(f,u)))
# Strict perturbations keep the set of maximal values in a finite model of a valued ring.
for p in (2,3,5):
    m=p**6
    def norm(x):
        x%=m
        if not x:return Q(0)
        e=0
        while x%p==0:x//=p;e+=1
        return Q(1,p**e)
    for _ in range(3000):
        h=[random.randrange(m) for _ in range(5)]
        H=max(map(norm,h))
        if not H:continue
        # choose perturbations individually with norm strictly below H
        v=0
        while Q(1,p**v)>=H:v+=1
        hp=[(x+p**v*random.randrange(m))%m for x in h]
        ck(max(map(norm,hp))==H)
        ck([i for i,x in enumerate(h) if norm(x)==H]
           ==[i for i,x in enumerate(hp) if norm(x)==H])
        # clearing denominators retains ratio inequalities; auxiliary constant forces
        # nonzero denominator in the transitivity construction.
        g=Q(p)**random.randint(-3,0)
        fs=[Q(p)**random.randint(-4,0) for _ in range(3)]
        N=random.randrange(6);ps=[norm(x)*g**N for x in hp]
        if ps[0]==0:continue
        b=Q(p)**(-20)
        # When lower bound b for denominator holds, the single rational domain
        # is exactly the conjunction of the original two sets of inequalities.
        if ps[0]*g>=b:
            direct=all(f<=g for f in fs) and all(x<=ps[0] for x in ps)
            combined=(all(ps[0]*f<=ps[0]*g for f in fs)
                      and all(x*g<=ps[0]*g for x in ps)
                      and b<=ps[0]*g)
            ck(direct==combined)
# Weighted maxima, including radii not powers of p (rational positive thresholds).
for p in (2,3,5):
    m=p**6
    def norm(x):
        x%=m
        if not x:return Q(0)
        e=0
        while x%p==0:x//=p;e+=1
        return Q(1,p**e)
    for _ in range(1500):
        h=[random.randrange(m) for _ in range(5)]
        r=[Q(1)]+[Q(random.randint(1,9),random.randint(1,9)) for _ in h[1:]]
        H=max(norm(x)/s for x,s in zip(h,r))
        if not H:continue
        hp=[]
        for x,s in zip(h,r):
            v=0
            while Q(1,p**v)>=s*H:v+=1
            hp.append((x+p**v*random.randrange(m))%m)
        ck(max(norm(x)/s for x,s in zip(hp,r))==H)
        ck([i for i,(x,s) in enumerate(zip(h,r)) if norm(x)/s==H]
           ==[i for i,(x,s) in enumerate(zip(hp,r)) if norm(x)/s==H])
        ck(all(norm(x)<=s*norm(h[0]) for x,s in zip(h,r))==
           all(norm(x)<=s*norm(hp[0]) for x,s in zip(hp,r)))
print(f"{checks} exact assertions PASS")
