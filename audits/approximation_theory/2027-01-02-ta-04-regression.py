"""Finite exact tests of central moments, polynomial expansion and saturation barriers."""
from fractions import Fraction as Q
from math import comb
from itertools import product
checks=0
def check(x):
    global checks
    assert x
    checks+=1

def weights(n,x):return [Q(comb(n,k))*x**k*(1-x)**(n-k) for k in range(n+1)]
def b(n,x,f):return sum(v*f(Q(k,n)) for k,v in enumerate(weights(n,x)))
# Full exact binomial moment enumeration including degenerate endpoints.
for n in range(1,36):
    for i in range(31):
        x=Q(i,30); w=x*(1-x);p=weights(n,x)
        z=[Q(k,n)-x for k in range(n+1)]
        moments=[sum(q*t**j for q,t in zip(p,z)) for j in range(5)]
        check(moments[0]==1);check(moments[1]==0);check(moments[2]==w/n)
        check(moments[3]==w*(1-2*x)/n**2);check(moments[4]==3*w*w/n**2+w*(1-6*w)/n**3)
        check(0<=moments[4]<=Q(7,16*n*n))
        e=sum(q*Q(k,n)**3 for k,q in enumerate(p))-x**3
        check(e==3*x*w/n+w*(1-2*x)/n**2)
        check(abs(e-3*x*w/n)<=Q(1,4*n*n));check(moments[2]<=Q(1,4*n))
        # Positive operator preserves affine functions, acts on quadratic barrier exactly.
        check(sum(q*(Q(k,n)*(1-Q(k,n))) for k,q in enumerate(p))==w*(1-Q(1,n)))
# Exact probability lower bound for the Hölder sharpness argument at 1/2.
for n in range(1,201):
    x=Q(1,2);p=weights(n,x);y=[(Q(k,n)-x)**2 for k in range(n+1)];
    prob=sum(q for q,t in zip(p,y) if t>=Q(1,8*n));part=sum(q*t for q,t in zip(p,y) if t>=Q(1,8*n));fourth=sum(q*t*t for q,t in zip(p,y))
    check(part>=Q(1,8*n));check(part*part<=fourth*prob);check(prob>=Q(1,12))
# Concrete saturation barrier f=w+x, l=x, g=(1-epsilon)w maximised at 1/2.
for n in range(1,81):
    for i in range(1,10):
        eps=Q(i,10);x=Q(1,2);f=lambda y:y+y*(1-y)
        g=lambda y:(1-eps)*y*(1-y)
        check(b(n,x,g)<=g(x));check(b(n,x,f)-f(x)<=-eps*x*(1-x)/n)
print(f'TA-04: {checks} exact assertions PASS')
