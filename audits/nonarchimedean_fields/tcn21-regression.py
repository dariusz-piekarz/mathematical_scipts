"""Finite exact computations of Witt ghost polynomials; not a universal proof."""
from random import Random
rng=Random(21)
checks=0
def ghost(x,p):
    return [sum(p**i*x[i]**(p**(n-i)) for i in range(n+1)) for n in range(len(x))]
def reconstruct(z,p):
    global checks
    x=[]
    for n,v in enumerate(z):
        d=v-sum(p**i*x[i]**(p**(n-i)) for i in range(n))
        q,r=divmod(d,p**n)
        assert r==0;checks+=1
        x.append(q)
    return x
for p in (2,3,5,7):
    for N in (1,2,3,4):
        M=p**N
        T=[]
        for a in range(p):
            x=a
            for n in range(1,N):
                rs=[x+j*p**n for j in range(p) if (pow(x+j*p**n,p,p**(n+1))-(x+j*p**n))%p**(n+1)==0]
                assert len(rs)==1;checks+=1
                x=rs[0]
            T.append(x)
        def val(x):
            return sum(p**i*T[a%p] for i,a in enumerate(x))%M
        for _ in range(250):
            a=[rng.randrange(p) for i in range(N)]
            b=[rng.randrange(p) for i in range(N)]
            ga=ghost(a,p);gb=ghost(b,p)
            s=reconstruct([u+v for u,v in zip(ga,gb)],p)
            m=reconstruct([u*v for u,v in zip(ga,gb)],p)
            z=reconstruct([-u for u in ga],p)
            assert val(s)==(val(a)+val(b))%M;checks+=1
            assert val(m)==val(a)*val(b)%M;checks+=1
            assert val(z)==-val(a)%M;checks+=1
            f=reconstruct(ghost(a+[0],p)[1:],p)
            assert [v%p for v in f]==a;checks+=1
            pa=reconstruct([p*u for u in ga],p)
            assert [v%p for v in pa]==([0]+a)[:N];checks+=1
print(f'{checks} exact ghost and residue-ring checks PASS')
