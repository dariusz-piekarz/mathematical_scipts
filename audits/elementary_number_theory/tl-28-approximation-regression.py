from math import gcd,isqrt
from fractions import Fraction

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def sign_surd(a,b,D):
    # sign(a+b*sqrt(D)), exact for non-square D
    if not b:
        return (a>0)-(a<0)
    if a==0 or (a>0)==(b>0):
        return (b>0)-(b<0)
    c=a*a-b*b*D
    return ((c>0)-(c<0))*((a>0)-(a<0))

def compare_errors(p,q,P,Q,D):
    # sign((q sqrtD-p)^2-(Q sqrtD-P)^2)
    return sign_surd(D*(q*q-Q*Q)+p*p-P*P,-2*(p*q-P*Q),D)

def small_error(p,q,D,K):
    # K * q^2 * (q sqrtD-p)^2 < 1
    return sign_surd(K*q*q*(D*q*q+p*p)-1,-2*K*p*q**3,D)<0

def conv(D,n):
    P,Q=0,1
    p0,p1,q0,q1=0,1,1,0
    out=[]
    for j in range(n):
        a=(P+isqrt(D))//Q
        p0,p1=p1,a*p1+p0
        q0,q1=q1,a*q1+q0
        out.append((p1,q1))
        P=a*Q-P
        Q=(D-P*P)//Q
    return out

for D in range(2,81):
    if isqrt(D)**2==D:
        continue
    cs=conv(D,13)
    for j in range(1,len(cs)-1):
        check(any(small_error(p,q,D,5) for p,q in cs[j-1:j+2]))
    for j,(P,Q) in enumerate(cs[:-1]):
        Qn=cs[j+1][1]
        if Qn>100:
            break
        for q in range(1,Qn):
            f=isqrt(D*q*q)
            for p in (f,f+1):
                c=compare_errors(p,q,P,Q,D)
                check(c>=0)
                if (p,q)!=(P,Q):
                    check(c>0)
    C=set(cs)
    for q in range(1,51):
        p0=isqrt(D*q*q)
        for p in (p0,p0+1):
            if gcd(p,q)==1 and small_error(p,q,D,4):
                check((p,q) in C)
    for N in range(1,31):
        # q alpha-p absolute <1/N; compare squares exactly
        found=False
        for q in range(1,N+1):
            p0=isqrt(D*q*q)
            for p in (p0,p0+1):
                if sign_surd(N*N*(D*q*q+p*p)-1,-2*N*N*p*q,D)<0:
                    found=True
        check(found)
# Dirichlet for signed rational numbers
for a in range(-20,21):
    for b in range(1,21):
        alpha=Fraction(a,b)
        for N in range(1,15):
            check(any(abs(q*alpha-p)<Fraction(1,N)
                      for q in range(1,N+1) for p in
                      ((q*alpha).numerator//(q*alpha).denominator,
                       (q*alpha).numerator//(q*alpha).denominator+1)))
print(f"TL-28: {checks} exact checks PASS")
