"""Exact Conway fraction, continued fraction and Schubert-Fox models."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


# Z[A]/(A^4+1), evaluating at exp(i*pi/4) is injective.
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def times(x,n):return tuple(n*a for a in x)
def apow(x,k):
    out=[0]*4
    for j,c in enumerate(x):
        d,r=divmod(j+k,4)
        out[r]+=(-1 if d%2 else 1)*c
    return tuple(out)


def tangle_models():
    checks=0
    one=(1,0,0,0);zero=(0,0,0,0)
    for n in range(8):
        for ops in product((1,-1,0),repeat=n):
            f,g=one,zero
            p,q,c=0,1,0
            kind="H"
            for op in ops:
                if op==1:
                    f,g=apow(f,-1),plus(apow(f,1),apow(g,-1))
                    p,q,c=p+q,q,c-1
                    kind={"H":"D","D":"H","V":"V"}[kind]
                elif op==-1:
                    f,g=apow(f,1),plus(apow(f,-1),apow(g,1))
                    p,q,c=p-q,q,c+1
                    kind={"H":"D","D":"H","V":"V"}[kind]
                else:
                    f,g=g,f
                    p,q,c=-q,p,c+2
                    kind={"H":"V","V":"H","D":"D"}[kind]
                assert gcd(p,q)==1
                assert f==times(apow(one,c),q)
                assert g==times(apow(one,c+2),p)
                assert kind=={(0,1):"H",(1,0):"V",(1,1):"D"}[(p%2,q%2)]
            checks+=1
    return checks


def continued_fraction(p,q):
    out=[]
    while q:
        a,r=divmod(p,q)
        out.append(a)
        p,q=q,r
    return out


def matrix_cf(cf):
    a,b,c,d=1,0,0,1
    for x in cf:a,b,c,d=a*x+b,a,c*x+d,c
    return a,b,c,d


def cf_models():
    count=0
    for p,q in product(range(-31,32),range(1,22)):
        if gcd(p,q)!=1:continue
        cf=continued_fraction(p,q)
        a,b,c,d=matrix_cf(cf)
        assert Fraction(a,c)==Fraction(p,q)
        assert a*d-b*c==(-1)**len(cf)
        if len(cf)>1:
            assert cf[-1]>=2 and all(x>0 for x in cf[1:])
            a2,b2,c2,d2=matrix_cf(cf[:-1]+[cf[-1]-1,1])
            assert (a,c)==(a2,c2)
        count+=1
    return count


def epsilon(p,q):
    return [(-1 if (i*q//p)%2 else 1) for i in range(1,p)]


def plus_walk(p,q):
    poly=Counter({0:1});s=0
    es=epsilon(p,q)
    for k,e in enumerate(es,1):
        s+=e
        poly[s]+=(-1 if k%2 else 1)
    return {j-s//2:c for j,c in poly.items() if c}


def inverse_word(w):return [(g,-s) for g,s in reversed(w)]


def fox(word,generator):
    """Abelianized Fox derivative; every meridian has image t."""
    out=Counter(); exponent=0
    for g,sign in word:
        if g==generator:
            out[exponent if sign==1 else exponent-1]+=sign
        exponent+=sign
    return {k:v for k,v in out.items() if v}


def fox_models():
    count=0
    for p in range(3,50,2):
        for q in range(-p+2,p,2):
            if gcd(p,q)!=1:continue
            es=epsilon(p,q)
            assert es==es[::-1]
            w=[("b" if k%2 else "a",e) for k,e in enumerate(es,1)]
            r=[("a",1)]+w+[("b",-1)]+inverse_word(w)
            da,db=fox(r,"a"),fox(r,"b")
            assert da=={k:-v for k,v in db.items()}
            P=plus_walk(p,q)
            assert P=={k-sum(es)//2:v for k,v in da.items()}
            assert P=={-k:v for k,v in P.items()}
            assert sum(P.values())==1
            assert abs(sum((-1 if k%2 else 1)*v for k,v in P.items()))==p
            assert sum(abs(v) for v in P.values())==p
            assert plus_walk(p,-q)==P
            r0=pow(q,-1,p)
            r1=r0 if r0%2 else r0-p
            assert plus_walk(p,r1)==P
            count+=1
    assert plus_walk(3,1)=={-1:1,0:-1,1:1}
    assert plus_walk(5,3)=={-1:-1,0:3,1:-1}
    assert plus_walk(7,3)=={-1:2,0:-3,1:2}
    assert plus_walk(7,1)=={j:(-1 if (j+3)%2 else 1) for j in range(-3,4)}
    return count+4


if __name__=="__main__":
    a,b,c=tangle_models(),cf_models(),fox_models()
    print(f"GW59: {a} bracket/parity, {b} continued fractions, {c} Schubert-Fox models PASS")
