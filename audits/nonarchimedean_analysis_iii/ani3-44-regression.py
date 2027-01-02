"""Exact finite Cauchy–Schwarz, projection, orthogonal rotation and partition models."""
from fractions import Fraction as Q
from itertools import product
count=0
def check(c):
    global count
    assert c
    count+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
v=(Q(-2),Q(-1),Q(0),Q(1),Q(2))
for x,y in product(product(v,repeat=3),repeat=2):
    a=dot(x,x);b=dot(y,y);c=dot(x,y)
    check(c*c<=a*b)
    check(dot(tuple(t+u for t,u in zip(x,y)),tuple(t+u for t,u in zip(x,y)))+
          dot(tuple(t-u for t,u in zip(x,y)),tuple(t-u for t,u in zip(x,y)))==2*(a+b))
    if b:
        p=tuple(c/b*t for t in y)
        z=tuple(t-u for t,u in zip(x,p))
        check(dot(z,y)==0)
        check(dot(p,p)+dot(z,z)==a)
# Exact Q(sqrt(2)) for the chapter's unending rotation model.
zero=(Q(0),Q(0));one=(Q(1),Q(0));h=(Q(0),Q(1,2))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def gd(x,y):
    s=zero
    for a,b in zip(x,y):s=add(s,mul(a,b))
    return s
N=31
r=(one,)+(zero,)*(N-1)
us=[]
for n in range(1,N):
    e=tuple(one if j==n else zero for j in range(N))
    u=tuple(mul(h,add(a,b)) for a,b in zip(r,e))
    r=tuple(mul(h,add(a,neg(b))) for a,b in zip(r,e))
    check(gd(u,u)==one and gd(r,r)==one and gd(u,r)==zero)
    check(mul(u[0],u[0])==(Q(1,2)**n,Q(0)))
    for w in us:
        check(gd(w,u)==zero and gd(w,r)==zero)
    us.append(u)
# Normalized characteristic functions: finite rational squared weights,
# so all square roots are actual rationals.
weights=(Q(1,4),Q(1,9),Q(1,16),Q(1,25))
root=(Q(1,2),Q(1,3),Q(1,4),Q(1,5))
def md(x,y):return sum(w*a*b for w,a,b in zip(weights,x,y))
for x in product(v,repeat=4):
    b=tuple(r*a for r,a in zip(root,x))
    check(sum(z*z for z in b)==md(x,x))
    for j in range(4):
        u=tuple(1/root[j] if i==j else Q(0) for i in range(4))
        check(md(u,u)==1)
        check(md(x,u)==b[j])
        check(md(x,u)**2<=md(x,x))
# Finite prefix of the formal orthogonal vector from maximality proof.
sqrt2=(Q(0),Q(1));z=one;w=[one]
for k in range(1,N):
    w.append(neg(z)); z=mul(z,sqrt2)
for k,u in enumerate(us,1):
    check(gd(w,u)==zero)
    check(mul(w[k],w[k])==(Q(2)**(k-1),Q(0)))
# Sharp squared norm estimates for finite sums of coefficients.
for n in range(1,8):
    for x in product((Q(-1),Q(0),Q(1)),repeat=n):
        check(sum(x)**2<=n*dot(x,x))
    check(Q(n)**2==n*dot((Q(1),)*n,(Q(1),)*n))
print(f'{count} exact assertions PASS')
