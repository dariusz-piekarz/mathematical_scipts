"""Finite exact regressions for TA-01; not proofs of infinite-dimensional results."""
from fractions import Fraction as Q
from itertools import product
checks=0
def check(cond):
    global checks
    assert cond
    checks += 1

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def norm1_weighted(x):
    return sum(a*abs(b) for a,b in zip((1,2,1),x))

def norminf(x):return max(map(abs,x))
# Dual quotient formula for M=span(1,-1,1) in R^3 with infinity norm;
# distances to the line are half the spread of (x1,-x2,x3).
for x in product(range(-6,7),repeat=3):
    y=(x[0],-x[1],x[2]); a=min(y);b=max(y); t=Q(a+b,2); e=Q(b-a,2)
    m=(t,-t,t);check(norminf(tuple(u-v for u,v in zip(x,m)))==e)
    j=y.index(b);k=y.index(a)
    if e:
        l=[Q(0)]*3;l[j]+=Q(1,2)*(1,-1,1)[j];l[k]-=Q(1,2)*(1,-1,1)[k]
        check(sum(map(abs,l))==1 and dot(l,(1,-1,1))==0 and dot(l,x)==e)
    else:check(x==m)
    for t2 in map(lambda n:Q(n,2),range(-12,13)):
        check(norminf((x[0]-t2,x[1]+t2,x[2]-t2))>=e)
# L1 weighted median, for rational perturbations and its exact sign criterion.
for i in range(-400,401):
    t=Q(i,40); err=norm1_weighted((-1-t,-t,2-t))
    check(err>=3+2*abs(t));check(abs(dot((-1,0,1),(t,t,t)))<=2*abs(t))
    if 0<=t<=2:check(err==3+2*t)
# Lp criterion, even powers p=2,4. For f=(r,-r), constants best p=0;
# moment vanishes and binomial expansion gives exact positive difference.
for x,t in product(range(-30,31),repeat=2):
    for power in (2,4):
        check(x**(power-1)+(-x)**(power-1)==0)
        z=(x-t)**power+(-x-t)**power-2*x**power
        check(z==(2*t*t if power==2 else 12*x*x*t*t+2*t**4))
        check(z>=0 and (z==0)==(t==0))
# L∞ approximate certificates from exact endpoints of two intervals.
for n in range(2,2002):
    u=Q(1,n); l=1-u
    upper=(Q(1,2)-l*l/2)-(1-l)/2
    lower=u*u/2-u/2
    val=Q(n,2)*(upper-lower)
    check(val==Q(1,2)-Q(1,2*n) and val<Q(1,2))
# Finite C(K) certificate and sharp linear growth at r=(1,1,0).
for n in range(-800,801):
    t=Q(n,20); h=(t,-t,t); err=norminf((1-t,1+t,-t));
    check(err==1+abs(t));check(max(-h[0],-h[1])==abs(t))
    check(Q(1,2)*h[0]+Q(1,2)*h[1]==0)
# Algebraic equivalent of the Hilbert quotient tending to zero.
for n in range(1,1001):
    t=Q(1,n);check((1+t*t)<(1+t)**2);check(t*t<=t)
# Complexification of a real weighted L1 functional. Pythagorean
# points give exact norms without relying on floating square roots.
for a,b in product(range(-5,6),repeat=2):
    for c,d in product([(-3,4,5),(0,0,0),(5,12,13),(8,-15,17)],repeat=2):
        ca,cb=Q(a,5),Q(b,5)
        bound=max(abs(ca),abs(cb))*(c[2]+2*d[2])
        re=ca*c[0]+2*cb*d[0]
        im=ca*c[1]+2*cb*d[1]
        check(re*re+im*im<=bound*bound)
        check(ca*(-c[1])+2*cb*(-d[1])==-im)
print(f'TA-01: {checks} exact assertions PASS')
