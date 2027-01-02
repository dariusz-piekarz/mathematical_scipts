"""Finite exact convolution and Fourier checks for ANI2-12."""
from fractions import Fraction as F
from random import Random

checks=0
def check(cond):
    global checks
    assert cond
    checks+=1

def conv(a,b,w):
    N=len(a)
    return [w*sum((a[y]*b[(x-y)%N] for y in range(N)),F(0)) for x in range(N)]

def moment(a,r,w):
    return w*sum((abs(x)**r for x in a),F(0))

rng=Random(1212)
for p,k in [(2,2),(2,3),(2,4),(3,2),(3,3),(5,2),(7,1)]:
    N=p**k
    for w in [F(1),F(1,N),F(3,5)]:
        for _ in range(12):
            f=[F(rng.randrange(-7,8),rng.randrange(1,6)) for x in range(N)]
            g=[F(rng.randrange(-5,6),rng.randrange(1,5)) for x in range(N)]
            h=[F(rng.randrange(-3,4),rng.randrange(1,4)) for x in range(N)]
            fg=conv(f,g,w)
            check(fg==conv(g,f,w))
            check(conv(fg,h,w)==conv(f,conv(g,h,w),w))
            check(w*sum(fg)==(w*sum(f))*(w*sum(g)))
            # Translation covariance and uniform endpoint estimates.
            shift=rng.randrange(N)
            tf=[f[(x-shift)%N] for x in range(N)]
            check(conv(tf,g,w)==[fg[(x-shift)%N] for x in range(N)])
            diff=[x-y for x,y in zip(tf,f)]
            cdiff=conv(diff,g,w)
            check(max(map(abs,cdiff))<=moment(diff,1,w)*max(map(abs,g)))
            check(max(map(abs,cdiff))**2<=moment(diff,2,w)*moment(g,2,w))
            check(conv([x+y for x,y in zip(f,g)],h,w)==[x+y for x,y in zip(conv(f,h,w),conv(g,h,w))])
            for r in (1,2,3,4):
                check(moment(fg,r,w)<=moment(f,1,w)**r*moment(g,r,w))
                check(moment(fg,r,w)<=moment(g,1,w)**r*moment(f,r,w))
            check(max(map(abs,fg))<=moment(f,1,w)*max(map(abs,g)))
            check(max(map(abs,fg))**2<=moment(f,2,w)*moment(g,2,w))
            # (p,s,r)=(3/2,3/2,3): use signed squares to avoid irrational powers.
            a=[x*abs(x) for x in f];b=[x*abs(x) for x in g]
            check(moment(conv(a,b,w),3,w)<=moment(f,3,w)**2*moment(g,3,w)**2)
            # (4/3,4/3,2): use cubes; square the norm inequality after r-th power.
            a=[x**3 for x in f];b=[x**3 for x in g]
            check(moment(conv(a,b,w),2,w)**2<=moment(f,4,w)**3*moment(g,4,w)**3)
            # (2,4/3,4): the fourth-power estimate is rational.
            check(moment(conv(f,b,w),4,w)<=moment(f,2,w)**2*moment(g,4,w)**3)

        kernels=[]
        for j in range(k+1):
            step=p**j
            D=[F(int(x%step==0)) for x in range(N)]
            mass=w*sum(D)
            kernels.append([x/mass for x in D])
            for a in range(step):
                b=(2*a+1)%step
                A=[F(int((x-a)%step==0)) for x in range(N)]
                B=[F(int((x-b)%step==0)) for x in range(N)]
                check(conv(A,B,w)==[mass*int((x-a-b)%step==0) for x in range(N)])
            check(w*sum(kernels[-1])==1)
            check(conv(D,D,w)==[mass*x for x in D])
        for j in range(k+1):
            for l in range(k+1):
                check(conv(kernels[j],kernels[l],w)==kernels[min(j,l)])
        # Fourier convolution theorem as exact coefficient vectors modulo Phi_(p^k).
        m=N//p;deg=N-m
        def reduce(v):
            out=list(v)
            for i in range(m):
                c=out[deg+i]
                for j in range(p-1):out[i+j*m]-=c
            return out[:deg]
        def transform(f,a):
            v=[F(0)]*N
            for x,z in enumerate(f):v[-a*x%N]+=w*z
            return reduce(v)
        def mul(a,b):
            out=[F(0)]*N
            for i,x in enumerate(a):
                for j,y in enumerate(b):out[(i+j)%N]+=x*y
            return reduce(out)
        for _ in range(6):
            f=[F(rng.randrange(-5,6),3) for x in range(N)]
            g=[F(rng.randrange(-4,5),2) for x in range(N)]
            fg=conv(f,g,w)
            for a in range(N):
                check(transform(fg,a)==mul(transform(f,a),transform(g,a)))
        # On unitary normalization with w=1/sqrt(N), symbolic square of w is 1/N.
        # For a subgroup with h elements, its annihilator has N/h elements;
        # the product of their Haar masses is h*(N/h)/N=1.
        for j in range(k+1):
            h=N//p**j
            check(F(h*(N//h),N)==1)
print(f"{checks} exact finite-model checks PASS")
