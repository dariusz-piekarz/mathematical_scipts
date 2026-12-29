"""Finite exact regressions for Fitting-ideal supplement."""
from itertools import product
from math import gcd
checks=0
def check(ok):
    global checks
    assert ok
    checks+=1
for n,p in [(4,2),(8,2),(9,3)]:
    R=range(n)
    for a,b,c,d in product(R,repeat=4):
        det=(a*d-b*c)%n
        fit=[gcd(det,n),gcd(gcd(gcd(gcd(a,b),c),d),n),1]
        image={( (a*x+b*y)%n,(c*x+d*y)%n ) for x,y in product(R,repeat=2)}
        imgmod={( (a*x+b*y)%p,(c*x+d*y)%p ) for x,y in product(range(p),repeat=2)}
        mu=next(r for r in range(3) if p**r*len(imgmod)==p*p)
        cardinal=n*n//len(image)
        for r in range(3):
            check((fit[r]==1)==(mu<=r))
            prev=n if r==0 else fit[r-1]
            check((fit[r]==1 and prev==n)==(mu==r and cardinal==n**r))
        for q in range(2,n+1):
            if n%q:continue
            aa,bb,cc,dd=(x%q for x in (a,b,c,d))
            fit_q=[gcd((aa*dd-bb*cc)%q,q),gcd(gcd(gcd(gcd(aa,bb),cc),dd),q),1]
            check([gcd(f,q) for f in fit]==fit_q)
print(f'AP-05 supplement: {checks} exact checks PASS')
