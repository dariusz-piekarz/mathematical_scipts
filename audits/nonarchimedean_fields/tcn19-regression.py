"""Finite exact checks of Teichmuller representatives, multiplication and Frobenius."""
n=0
for p in (2,3,5,7,11,13,17,19):
    for N in range(1,8):
        modulus=p**N
        reps=[]
        for a in range(p):
            x=a
            for j in range(1,N):
                candidates=[x+k*p**j for k in range(p)]
                roots=[r for r in candidates if (pow(r,p,p**(j+1))-r)%p**(j+1)==0]
                assert len(roots)==1;n+=1
                x=roots[0]
            assert x%p==a;n+=1
            assert pow(x,p,modulus)==x;n+=1
            reps.append(x)
        for a in range(p):
            for b in range(p):
                assert reps[a]*reps[b]%modulus==reps[(a*b)%p];n+=1
# Unramified quadratic over Q_2: Z/(2^N)[z]/(z²+z+1).
for N in range(1,9):
    M=2**N
    def add(a,b):
        return ((a[0]+b[0])%M,(a[1]+b[1])%M)
    def mul(a,b):
        x,y=a;u,v=b
        return ((x*u-y*v)%M,(x*v+y*u-y*v)%M)
    def power(a,e):
        r=(1,0)
        for _ in range(e):
            r=mul(r,a)
        return r
    one=(1,0);z=(0,1);z2=power(z,2)
    reps=[(0,0),one,z,z2]
    assert len({(a%2,b%2) for a,b in reps})==4;n+=1
    assert power(z,3)==one;n+=1
    assert all(power(a,4)==a for a in reps);n+=1
    for a in reps:
        for b in reps:
            assert mul(a,b) in reps;n+=1
    def sigma(a):
        return add((a[0],0),mul((a[1],0),z2))
    for a in reps:
        assert sigma(a)==power(a,2);n+=1
        assert sigma(sigma(a))==a;n+=1
print(f'{n} exact Teichmuller congruence checks PASS')
