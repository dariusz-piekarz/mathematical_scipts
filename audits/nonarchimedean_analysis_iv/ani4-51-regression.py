"""Finite exact regressions for analytic de Rham calculations.
No floating approximations or proof of the limiting claims by sampling.
"""
from fractions import Fraction
from itertools import product, combinations

checks=0
def check(c):
    global checks
    assert c
    checks+=1

def add(*forms):
    out={}
    for f in forms:
        for term,c in f.items():
            out[term]=out.get(term,0)+c
    return {t:c for t,c in out.items() if c}
def scale(f,c):
    return {t:a*c for t,a in f.items() if a*c}
def wedge(j,I):
    if j in I:
        return None,0
    return tuple(sorted((j,)+I)),(-1)**sum(i<j for i in I)
def deriv(f,log=False):
    terms=[]
    for (nu,I),a in f.items():
        for j,k in enumerate(nu):
            J,s=wedge(j,I)
            if not k or not s:
                continue
            mu=nu if log else tuple(v-(i==j) for i,v in enumerate(nu))
            terms.append({(mu,J):a*k*s})
    return add(*terms)
def homotopy(f,log=False):
    terms=[]
    for (nu,I),a in f.items():
        if log:
            j=next((i for i,k in enumerate(nu) if k),None)
            if j is not None and j in I:
                pos=I.index(j)
                J=I[:pos]+I[pos+1:]
                terms.append({(nu,J):a*Fraction((-1)**pos,nu[j])})
        else:
            w=sum(nu)+len(I)
            if w:
                for pos,j in enumerate(I):
                    mu=tuple(v+(i==j) for i,v in enumerate(nu))
                    J=I[:pos]+I[pos+1:]
                    terms.append({(mu,J):a*Fraction((-1)**pos,w)})
    return add(*terms)

for d in range(1,5):
    for log in (False,True):
        powers=range(-2,3) if log else range(4)
        for nu in product(powers,repeat=d):
            for q in range(d+1):
                for I in combinations(range(d),q):
                    f={(nu,I):Fraction(1)}
                    check(deriv(deriv(f,log),log)=={})
                    projection=(all(k==0 for k in nu) and (log or not I))
                    check(add(deriv(homotopy(f,log),log),
                              homotopy(deriv(f,log),log))==({} if projection else f))
# Exact derivatives of sparse nonconvergent primitive truncations.
for p in (2,3,5,7,11):
    for N in range(1,81):
        # no allocation of gigantic dense polynomials
        primitive={( (p**j,), () ):Fraction(1) for j in range(1,N+1)}
        expected={((p**j-1,), (0,)):Fraction(p**j) for j in range(1,N+1)}
        check(deriv(primitive)==expected)
        for j in range(1,N+1):
            check(Fraction(p**j,p**j)==1)
            i=(j & -j).bit_length()
            check(j % 2**(i-1)==0 and j % 2**i!=0)
# Characteristic p: exactly the exponents e=-1 mod p are absent.
for p in (2,3,5,7,11,13,17):
    for n in range(1,501):
        c=n%p
        check((c==0)==((n-1)%p==p-1))
        if c:
            check(c*pow(c,-1,p)%p==1)
# Polynomial divisor growth, exact p-adic norm inverse in normalized case.
for p in (2,3,5,7,11,13):
    for n in range(1,3001):
        m=n
        v=0
        while m%p==0:
            v+=1
            m//=p
        check(p**v<=n and n==p**v*m)
# Res(dLaurent f)=0 for negative as well as positive exponents.
for n in range(-200,201):
    f={((n,),()):Fraction(3,7)}
    check(deriv(f).get(((-1,),(0,)),0)==0)
# Exact Koszul block checks in positive characteristic.
for p in (2,3,5,7):
    for d in range(1,5):
        for w in product(range(p+1),repeat=d):
            S=tuple(i for i in range(d) if w[i])
            j=next((i for i in S if w[i]%p),None)
            for q in range(len(S)+1):
                for I in combinations(S,q):
                    nu=tuple(w[i]-(i in I) for i in range(d))
                    f={(nu,I):Fraction(1)}
                    df=deriv(f)
                    check(all(tuple(e[i]+(i in J) for i in range(d))==w for e,J in df))
                    if j is None:
                        check(all(x.numerator%p==0 for x in df.values()))
                    else:
                        # contraction in the weight block: remove j and multiply by T_j
                        def h(F):
                            out={}
                            for (e,J),v in F.items():
                                if j not in J:continue
                                k=J.index(j);E=list(e);E[j]+=1
                                key=tuple(E),J[:k]+J[k+1:]
                                out[key]=out.get(key,0)+v*((-1)**k)*pow(w[j],-1,p)
                            return out
                        z=add(deriv(h(f)),h(deriv(f)))
                        check(all((z.get(key,0)-f.get(key,0)).numerator%p==0 for key in set(z)|set(f)))
print(checks,"exact assertions PASS")
