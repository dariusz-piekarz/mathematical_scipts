"""Finite exact conic congruences and cyclic multiplication carry checks."""
from itertools import product
checks=0
def vp(x,p):
    k=0
    while x%p==0:x//=p;k+=1
    return k,x
def hilbert(a,b,p):
    alpha,u=vp(a,p);beta,v=vp(b,p)
    if p==2:
        eps=lambda x:((x-1)//2)%2
        omg=lambda x:((x*x-1)//8)%2
        return (-1)**(eps(u)*eps(v)+alpha*omg(v)+beta*omg(u))
    def chi(u):return 1 if pow(u%p,(p-1)//2,p)==1 else -1
    return chi(-1)**(alpha*beta)*chi(u)**beta*chi(v)**alpha
def primitive_conic(a,b,M):
    sq={x*x%M for x in range(M)}
    coeff=[1,-a,-b]
    # At least one coordinate is a unit, so scale it to 1.
    for j in range(3):
        others=[i for i in range(3) if i!=j]
        first={coeff[others[0]]*x%M for x in sq}
        if any((-coeff[j]-coeff[others[1]]*y)%M in first for y in sq):
            return True
    return False
for p in (2,3,5,7,11,13):
    if p==2:
        classes=[(2**i)*(-1)**j*5**k for i,j,k in product(range(2),repeat=3)]
        M=2**7
    else:
        eta=next(x for x in range(2,p) if pow(x,(p-1)//2,p)!=1)
        classes=[1,eta,p,eta*p]
        M=p**3
    for a,b in product(classes,repeat=2):
        s=hilbert(a,b,p)
        assert s==hilbert(b,a,p);checks+=1
        assert primitive_conic(a,b,M)==(s==1);checks+=1
        for c in classes:
            assert hilbert(a,b*c,p)==s*hilbert(a,c,p);checks+=1
    assert all(any(hilbert(a,b,p)==-1 for b in classes) for a in classes if a!=1);checks+=1
for n in range(1,20):
    for i,j,k in product(range(n),repeat=3):
        assert (i+j)//n+((i+j)%n+k)//n==(j+k)//n+(i+(j+k)%n)//n==(i+j+k)//n;checks+=1
print(f'{checks} exact symbol and cyclic carry checks PASS')
