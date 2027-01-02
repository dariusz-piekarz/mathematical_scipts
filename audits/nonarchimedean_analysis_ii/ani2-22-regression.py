"""Finite models for products, pushforwards, Fubini, and convolution."""
from fractions import Fraction as F
from random import Random
rng=Random(2201)
checks=0
def check(c):
    global checks
    assert c
    checks+=1

def vp(x,p):
    t=0
    while x%p==0:x//=p;t+=1
    return t

def abs_p(x,p):
    if not x:return F(0)
    return F(p)**(vp(x.denominator,p)-vp(x.numerator,p))

for N,M in [(4,9),(9,4),(5,5),(8,8),(9,9)]:
    for p in (2,3,5):
        norm=lambda a:max(abs_p(x,p) for x in a)
        for _ in range(10):
            a=[F(rng.randrange(-7,8),p**rng.randrange(4)) for i in range(N)]
            b=[F(rng.randrange(-7,8),p**rng.randrange(4)) for i in range(M)]
            f=[[F(rng.randrange(-7,8),p**rng.randrange(4)) for j in range(M)] for i in range(N)]
            prod=[x*y for x in a for y in b]
            check(norm(prod)==norm(a)*norm(b))
            flat=sum(a[i]*b[j]*f[i][j] for i in range(N) for j in range(M))
            left=sum(a[i]*sum(b[j]*f[i][j] for j in range(M)) for i in range(N))
            right=sum(b[j]*sum(a[i]*f[i][j] for i in range(N)) for j in range(M))
            check(flat==left==right)
            check(abs_p(flat,p)<=norm(a)*norm(b)*norm([x for row in f for x in row]))
            for i in range(N):
                check(abs_p(sum(b[j]*f[i][j] for j in range(M)),p)<=norm(b)*norm(f[i]))
            # Restriction and multiplication by function, exact finite integrals.
            A=[i for i in range(N) if rng.randrange(2)]
            h=[F(rng.randrange(-7,8),p**rng.randrange(4)) for i in range(N)]
            g=[F(rng.randrange(-7,8),p**rng.randrange(4)) for i in range(N)]
            weighted=[a[i]*h[i] for i in range(N)]
            check(sum(weighted[i]*g[i] for i in A)==sum(a[i]*h[i]*g[i] for i in A))
            check(norm(weighted)<=norm(a)*norm(h))
            check(norm(weighted)==max(abs_p(x,p)*abs_p(y,p) for x,y in zip(a,h)))
            # Pushforward along arbitrary finite map.
            T=[rng.randrange(M) for i in range(N)]
            image=[sum(a[i] for i in range(N) if T[i]==j) for j in range(M)]
            g2=[F(rng.randrange(-7,8),p**rng.randrange(4)) for j in range(M)]
            check(norm(image)<=norm(a))
            check(sum(x*y for x,y in zip(image,g2))==sum(a[i]*g2[T[i]] for i in range(N)))

# Compact-group convolution finite quotients and compatibility under
# reduction, also positive characteristic (including dividing order).
for N in (4,8,9,16,25):
    for ell in (0,2,3,5,7):
        reduce=lambda x: x if not ell else x%ell
        for _ in range(12):
            a=[rng.randrange(-5,6) for i in range(N)]
            b=[rng.randrange(-5,6) for i in range(N)]
            c=[rng.randrange(-5,6) for i in range(N)]
            conv=lambda x,y:[reduce(sum(x[i]*y[(j-i)%N] for i in range(N))) for j in range(N)]
            check(conv(a,b)==conv(b,a))
            check(conv(conv(a,b),c)==conv(a,conv(b,c)))
            t=rng.randrange(N)
            delta=[int(t==i) for i in range(N)]
            check(conv(delta,a)==[reduce(a[(j-t)%N]) for j in range(N)])
            for q in range(1,N+1):
                if N%q:continue
                push=lambda x:[reduce(sum(x[i] for i in range(N) if i%q==j)) for j in range(q)]
                U,V=push(a),push(b)
                check(push(conv(a,b))==[reduce(sum(U[i]*V[(j-i)%q] for i in range(q))) for j in range(q)])

# Nonproper addition: only diagonal pairs x_j,-x_k land in Z_p.
for p in (2,3,5):
    for N in range(1,12):
        points=[F(p)**(-j) for j in range(1,N+1)]
        for i,j in [(i,j) for i in range(N) for j in range(N)]:
            v=points[i]-points[j]
            check((abs_p(v,p)<=1)==(i==j))
        check(sum(abs_p(x-y,p)<=1 for x in points for y in points)==N)
        for ell in (0,2,3,5):
            check((N+1)-N==1 if not ell else ((N+1)-N)%ell==1)

# A vanishing sequence of point masses yields a Cauchy convolution
# against unit point masses on the opposite escaping sequence.
for p in (2,3,5,7):
    for j in range(1,20):
        s=sum(F(p)**i for i in range(1,j+1))
        t=F(p,1-p)
        check(abs_p(t-s,p)==F(1,p**(j+1)))
        check(abs_p(F(p)**(j+1),p)==F(1,p**(j+1)))
print(f"{checks} exact finite-model checks PASS")
