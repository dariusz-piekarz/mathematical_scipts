"""Finite exact arithmetic checks for the Carlitz chapter, not general proofs."""
from fractions import Fraction
from itertools import product
from random import Random
from sympy import Poly, symbols

checks=0
rng=Random(24)

def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1

# independent product of all monic polynomials and the recurrence
T=symbols('T')
for p in (2,3,5):
    D=Poly(1,T,modulus=p)
    for n in range(4):
        if n:
            D=Poly(T**(p**n)-T,T,modulus=p)*D**p
        prod_monic=Poly(1,T,modulus=p)
        for coeffs in product(range(p),repeat=n):
            prod_monic*=Poly(T**n+sum(c*T**i for i,c in enumerate(coeffs)),T,modulus=p)
        eq(D,prod_monic)
        D_closed=Poly(1,T,modulus=p)
        for i in range(n):
            D_closed*=Poly(T**(p**n)-T**(p**i),T,modulus=p)
        eq(D,D_closed)

# Exact operations in F_(p^d), encoded by base-p digits.
def finite_field(p,d):
    for c in product(range(p),repeat=d):
        if c[0] and Poly(T**d+sum(v*T**i for i,v in enumerate(c)),T,modulus=p).is_irreducible:
            mod=list(c)
            break
    else:
        raise AssertionError("no irreducible")
    def digits(a):
        return [(a//p**i)%p for i in range(d)]
    def enc(a):
        return sum((v%p)*p**i for i,v in enumerate(a))
    def add(a,b):
        return enc([x+y for x,y in zip(digits(a),digits(b))])
    def neg(a):
        return enc([-x for x in digits(a)])
    def mul(a,b):
        x,y=digits(a),digits(b)
        z=[0]*(2*d-1)
        for i,u in enumerate(x):
            for j,v in enumerate(y):
                z[i+j]=(z[i+j]+u*v)%p
        for i in range(2*d-2,d-1,-1):
            c=z[i]
            for j,v in enumerate(mod):
                z[i-d+j]=(z[i-d+j]-c*v)%p
        return enc(z[:d])
    def power(a,n):
        b=1
        while n:
            if n&1:
                b=mul(b,a)
            a=mul(a,a)
            n//=2
        return b
    def inv(a):
        assert a
        return power(a,p**d-2)
    return add,neg,mul,power,inv

for p in (2,3,5):
    add,neg,mul,power,inv=finite_field(p,5)
    q=p
    N=5
    def div(a,b):return mul(a,inv(b))
    def comp(a,b):
        out=[0]*N
        for n in range(N):
            for i in range(n+1):
                out[n]=add(out[n],mul(a[i],power(b[n-i],q**i)))
        return out
    def hadd(a,b): return [add(x,y) for x,y in zip(a,b)]
    def scale(a,c): return [mul(c,x) for x in a]
    ident=[1]+[0]*(N-1)
    count=0
    for theta in range(1,p**5):
        if power(theta,p)==theta:
            continue
        if count>=22: break
        count+=1
        D=[1]
        L=[1]
        for n in range(1,N):
            bracket=add(power(theta,q**n),neg(theta))
            assert bracket
            D.append(mul(bracket,power(D[-1],q)))
            L.append(mul(neg(bracket),L[-1]))
        E=[inv(d) for d in D]
        M=[inv(l) for l in L]
        C=[theta,1]+[0]*(N-2)
        thetaX=[theta]+[0]*(N-1)
        eq(comp(E,M),ident)
        eq(comp(M,E),ident)
        eq(comp(E,thetaX),comp(C,E))
        eq(comp(M,C),scale(M,theta))
        powers=[ident]
        for n in range(1,N):
            powers.append(comp(C,powers[-1]))
        def fval(a):
            y=0
            for c in reversed(a):
                y=add(mul(y,theta),c)
            return y
        def C_a(a):
            c=[0]*N
            for i,ai in enumerate(a):
                c=hadd(c,scale(powers[i],ai))
            return c
        for _ in range(10):
            a=[rng.randrange(p) for _ in range(3)]
            b=[rng.randrange(p) for _ in range(3)]
            ab=[0]*5
            for i,u in enumerate(a):
                for j,v in enumerate(b):
                    ab[i+j]=(ab[i+j]+u*v)%p
            ca=C_a(a); cb=C_a(b)
            eq(comp(ca,cb),C_a(ab))
            eq(comp(E,[fval(a)]+[0]*(N-1)),comp(ca,E))
            eq(comp(M,ca),scale(M,fval(a)))
            eq(ca[0],fval(a))
        # Verify telescoping for product formula in a formal indeterminate
        # lambda has lambda^(q−1)=−theta, so lambda^(q^n)/lambda
        # reduces to the power of −theta indicated in the chapter.
        P=1
        total=1
        for n in range(1,N):
            u=power(inv(theta),q**n-1)
            P_new=div(P,add(1,neg(u)))
            coeff=div(power(neg(theta),(q**n-1)//(q-1)),L[n])
            eq(coeff,mul(u,P_new))
            eq(coeff,add(P_new,neg(P)))
            total=add(total,coeff)
            eq(total,P_new)
            P=P_new

# valuation exponents at both places; compare independent finite sums,
# exact critical radius via Fraction, and maxima of weighted coefficient indices.
for q in (2,3,4,5,7,8,9,11,16,25):
    Dinf=Linf=Dfin=Lfin=0
    for n in range(1,15):
        Dinf=q**n+q*Dinf
        Linf+=q**n
        Dfin=1+q*Dfin
        Lfin+=1
        eq(Dinf,n*q**n)
        eq(Linf,q*(q**n-1)//(q-1))
        eq(Dfin,(q**n-1)//(q-1))
        eq(Lfin,n)
        for shift in range(-4,5):
            r=Fraction(q,q-1)+shift
            eq(q**n*r-Linf,Fraction(q,q-1)+q**n*shift)
            rfin=Fraction(1,q-1)+shift
            # log base rho: coefficient absolute value rho^(-Dfin)
            eq(q**n*rfin-Dfin,Fraction(1,q-1)+q**n*shift)
        eq(Fraction(n*q**n,q**n-1)>=Fraction(q,q-1),True)
    for m in range(25):
        vals=[q**n*(m+Fraction(q,q-1)-n) for n in range(m+7)]
        eq([n for n,v in enumerate(vals) if v==max(vals)],[m,m+1])
        for n in range(m+6):
            eq(vals[n+1]-vals[n],(q-1)*q**n*(m-n))
        eq(sum((q-1)*q**d for d in range(m+1))+1,q**(m+1))
        for d in range(1,10):
            for degb in range(d):
                eq(Fraction(q,q-1)+degb-d<Fraction(q,q-1),True)

for q in (2,3,4,5,7,8,9,11,16,25):
    for n in range(2,12):
        # Exponents relative to rho<1. The q-th power dominates rho*x.
        x=Fraction(1,q**(n-1)*(q-1))
        prev=Fraction(1,q**(n-2)*(q-1))
        eq(q*x,prev)
        eq(q*x<1+x,True)
        eq(sum(q**j-q**(j-1) for j in range(1,n+1))+1,q**n)
print(f"ANI1-24: {checks} exact checks PASS")
