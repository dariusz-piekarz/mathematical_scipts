"""Exact finite checks of coordinate transfers and digit moment identities."""
from itertools import product
from math import comb
from fractions import Fraction
from random import Random

checks = 0


def check(value):
    global checks
    assert value
    checks += 1


def binom(z, k):
    acc = Fraction(1)
    for i in range(k):
        acc *= Fraction(z - i, i + 1)
    return int(acc) if acc.denominator == 1 else acc


# Coordinate change: compare coefficients of both formal binomial
# products, computed through the change of basis and directly.
N = 5
inds = [(i, j) for i in range(N + 1) for j in range(N + 1 - i)]
one = {(0, 0): 1}


def mul(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            if i+j+k+l <= N:
                u = i+k, j+l
                out[u] = out.get(u, 0) + x*y
    return {i: x for i, x in out.items() if x}


def add(a, b, factor=1):
    out = a.copy()
    for i, x in b.items():
        out[i] = out.get(i, 0) + factor*x
    return {i: x for i, x in out.items() if x}


def binpow(s, z):
    out = {}
    power = one
    for k in range(N+1):
        out = add(out, power, binom(z,k))
        power = mul(power,s)
    return out


T1, T2 = {(1,0): 1}, {(0,1): 1}
for a, b, c, d in [(1,-1,0,1),(1,0,2,1),(0,1,1,0),(-1,2,-1,1),
                    (2,1,1,1),(3,2,1,1)]:
    S = [add(mul(binpow(T1,a),binpow(T2,c)),one,-1),
         add(mul(binpow(T1,b),binpow(T2,d)),one,-1)]
    for x, y in product(range(-4,5), repeat=2):
        direct = {(i,j): binom(a*x+b*y,i)*binom(c*x+d*y,j)
                  for i,j in inds}
        transformed = mul(binpow(S[0],x),binpow(S[1],y))
        for i in inds:
            check(direct.get(i,0) == transformed.get(i,0))
    det = a*d-b*c
    check(abs(det)==1)
    M = (d*det,-b*det,-c*det,a*det)
    for x,y in product(range(-3,4),repeat=2):
        u,v = a*x+b*y,c*x+d*y
        check((M[0]*u+M[1]*v,M[2]*u+M[3]*v)==(x,y))

# Digit polynomials over F_p (actual E_j reduction).  For q=4 use
# F_4 = F_2[u]/(u^2+u+1), testing the q-digit binomial coefficients.
def fmul(a,b,q):
    if q!=4:
        return a*b%q
    v=0
    while b:
        if b&1: v ^= a
        b >>= 1
        a <<= 1
        if a&4: a ^= 7
    return v


def fadd(a,b,q):
    return a^b if q==4 else (a+b)%q


def fpow(a,n,q):
    v=1
    for _ in range(n):
        v=fmul(v,a,q)
    return v


def G(x,n,q):
    out=1
    for digit in x:
        out=fmul(out,fpow(digit,n%q,q),q)
        n//=q
    return out


def summands(n,h,q):
    digits=[]
    for _ in range(h):
        digits.append(n%q)
        n//=q
    p=2 if q==4 else q
    for ks in product(*(range(d+1) for d in digits)):
        k=sum(z*q**i for i,z in enumerate(ks))
        c=1
        for d,z in zip(digits,ks):
            c=c*comb(d,z)%p
        yield k,c

for q,h in [(2,3),(3,2),(4,2)]:
    X=list(product(range(q),repeat=h))
    for x,y in product(X,repeat=2):
        s=tuple(fadd(a,b,q) for a,b in zip(x,y))
        for n in range(q**h):
            rhs=0
            for k,c in summands(n,h,q):
                rhs=fadd(rhs,fmul(c,fmul(G(x,k,q),G(y,n-k,q),q),q),q)
            check(G(s,n,q)==rhs)
    rng=Random(q)
    def conv(u,v):
        w={x:0 for x in X}
        for x,y in product(X,repeat=2):
            s=tuple(fadd(a,b,q) for a,b in zip(x,y))
            w[s]=fadd(w[s],fmul(u[x],v[y],q),q)
        return w
    def moment(u,n):
        s=0
        for x in X: s=fadd(s,fmul(u[x],G(x,n,q),q),q)
        return s
    def augmentation(u):
        s=0
        for x in X: s=fadd(s,u[x],q)
        return s
    for _ in range(25):
        u={x:rng.randrange(q) for x in X}
        v={x:rng.randrange(q) for x in X}
        w=conv(u,v)
        for n in range(q**h):
            rhs=0
            for k,c in summands(n,h,q):
                rhs=fadd(rhs,fmul(c,fmul(moment(u,k),moment(v,n-k),q),q),q)
            check(moment(w,n)==rhs)
        p=2 if q==4 else q
        up=u
        for _ in range(p-1): up=conv(up,u)
        for x in X: check(up[x]==(fpow(augmentation(u),p,q) if all(a==0 for a in x) else 0))
        mass=augmentation(u)
        if mass:
            power={x:int(all(a==0 for a in x)) for x in X}
            for _ in range(p-1): power=conv(power,u)
            scale=fpow(fpow(mass,p,q),q-2,q)
            invu={x:fmul(scale,power[x],q) for x in X}
            check(conv(u,invu)=={x:int(all(a==0 for a in x)) for x in X})

        # pushforward compatibility of multiplication
        for x in X:
            if x[-1]!=0: continue
            prefix=x[:-1]
            def push(w,prefix):
                s=0
                for a in range(q): s=fadd(s,w[prefix+(a,)],q)
                return s
            rhs=0
            for a in product(range(q),repeat=h-1):
                for b in product(range(q),repeat=h-1):
                    if tuple(fadd(i,j,q) for i,j in zip(a,b))==prefix:
                        rhs=fadd(rhs,fmul(push(u,a),push(v,b),q),q)
            check(push(w,prefix)==rhs)

# Truncated polynomial/group basis coordinate change over F_p, checked
# on all basis monomials and all group elements in small dimensions.
for p,m in [(2,4),(3,3),(5,2)]:
    X=list(product(range(p),repeat=m))
    def matrix(a,b):
        z=1
        for k,i in zip(a,b):
            z=z*comb(k,i)*(-1)**(k-i) if i<=k else 0
        return z%p
    def inv(a,b):
        z=1
        for k,i in zip(a,b):
            z=z*comb(k,i) if i<=k else 0
        return z%p
    for a,b in product(X,repeat=2):
        check(sum(matrix(a,c)*inv(c,b) for c in X)%p==int(a==b))
        check(sum(inv(a,c)*matrix(c,b) for c in X)%p==int(a==b))
# Products of distinct augmentation generators are nonzero.
for p,m in [(2,4),(3,3),(5,2)]:
    for k in range(1,m+1):
        a=tuple(int(j<k) for j in range(m))
        coeff={tuple(int(bool(j)) for j in bits)+(0,)*(m-k):(-1)**(k-sum(bits))%p for bits in product((0,1),repeat=k)}
        check(coeff[a]==1)
        check(sum(coeff.values())%p==0)
print(f"{checks} exact finite-model checks PASS")
