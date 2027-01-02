"""Finite models: monic étale lifting in a square-zero extension and
cyclic annular powers. No simulation of properness."""
from random import Random
r=Random(30)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Over F_p[eps]/eps², represent (a,b), solve roots of P(X).
def add(a,b,p):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
def mul(a,b,p):return (a[0]*b[0]%p,(a[0]*b[1]+a[1]*b[0])%p)
def inv(a,p):
    c=pow(a[0],-1,p)
    return (c,-a[1]*c*c%p)
def sub(a,b,p):return add(a,(-b[0],-b[1]),p)
def ev(f,a,p):
    s=(0,0)
    for c in f[::-1]:s=add(mul(s,a,p),c,p)
    return s
for p in (2,3,5,7,11,13,17):
    for _ in range(2500):
        u=r.randrange(p)
        n=r.randrange(1,8)
        f=[(r.randrange(p),r.randrange(p)) for _ in range(n)]+[(1,0)]
        a=ev(f,(u,0),p)
        f[0]=sub(f[0],(a[0],0),p)
        df=[(j*f[j][0]%p,j*f[j][1]%p) for j in range(1,len(f))]
        initial=(u,r.randrange(p))
        a=ev(f,initial,p)
        eq(a[0],0)
        d=ev(df,initial,p)
        if d[0]:
            x=sub(initial,mul(a,inv(d,p),p),p)
            eq(ev(f,x,p),(0,0))
            eq(x[0],u)
            for k in range(p):
                eq(ev(f,(u,k),p)==(0,0),k==x[1])
# Annular Laurent polynomial decomposition in residue classes.
for n in range(1,25):
    for _ in range(300):
        coeff={i:r.randrange(-10,11) for i in range(-30,31)}
        grouped=[{} for i in range(n)]
        for k,a in coeff.items():
            q,j=divmod(k,n);grouped[j][q]=a
        rebuilt={n*q+j:a for j,g in enumerate(grouped) for q,a in g.items()}
        eq(rebuilt,coeff)
        eq(max(map(abs,coeff.values())),max(abs(a) for g in grouped for a in g.values()))
# Exact monic division with coefficients in a bounded valuation ring.
def poly_mul(a,b,m):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]=(z[i+j]+x*y)%m
    return z
for p in (2,3,5,7,11):
    mod=p**4
    for _ in range(500):
        P=[r.randrange(mod) for _ in range(r.randrange(1,5))]+[1]
        PN=[1]
        for j in range(r.randrange(1,4)):
            PN=poly_mul(PN,P,mod)
        d=len(PN)-1
        F=[p*r.randrange(p**3) for _ in range(25)]
        R=F[:]; Q=[0]*(len(F)-d)
        for k in range(len(F)-1,d-1,-1):
            c=R[k]; Q[k-d]=c
            for j,a in enumerate(PN):
                R[k-d+j]=(R[k-d+j]-c*a)%mod
        eq(R[d:],[0]*(len(R)-d))
        eq(all(z%p==0 for z in R+Q),True)
        reconstructed=poly_mul(Q,PN,mod)
        eq([(x+y)%mod for x,y in zip(reconstructed,R)],F)
        # Replacing a monic power by a p-divisible lift is strictly contractive.
        h=[p*r.randrange(p**3) for _ in range(3)]
        eq(all(z%(p*p)==0 for z in poly_mul(Q,h,mod)),True)
print(f'{checks} exact assertions PASS')
