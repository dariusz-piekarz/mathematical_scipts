"""Finite congruence checks for the quadratic Krasner example, not a proof."""
def vp(n,p):
    if n==0:
        return float('inf')
    n=abs(n); k=0
    while n%p==0:
        k+=1;n//=p
    return k
n=0
for p in (2,3,5,7,11,13,17,19):
    for k in range(3 if p==2 else 1,16):
        target=1+p**k
        # Square roots of target congruent to 1 mod p (or mod 4 for p=2).
        r=1
        start=3 if p==2 else 1
        assert (r*r-target)%p**start==0;n+=1
        for j in range(start,25):
            step=p**(j-1 if p==2 else j)
            roots=[r+d*step for d in range(p) if ((r+d*step)**2-target)%p**(j+1)==0]
            assert len(roots)==1;n+=1
            r=roots[0]
            assert (r*r-target)%p**(j+1)==0;n+=1
            assert vp(r-1,p)>vp(2,p);n+=1
            assert k+1>2*vp(2,p)+1;n+=1
print(f'{n} exact congruence checks PASS')
