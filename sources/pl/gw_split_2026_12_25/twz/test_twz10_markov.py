"""Finite exact Markov stabilization and trace closure regression."""
from itertools import product
from test_twz07_jones import normalized


def perm(n, word):
    p=list(range(n))
    for g in word:
        j=abs(g)-1;p[j],p[j+1]=p[j+1],p[j]
    return p


def cycles(p):
    seen=set();count=0
    for i in range(len(p)):
        if i not in seen:
            count+=1
            while i not in seen:
                seen.add(i);i=p[i]
    return count


words=0;conjugacies=0;stabilizations=0
for n in (1,2,3):
    letters=tuple(g for k in range(1,n) for g in (k,-k))
    for length in range(4):
        for w in product(letters,repeat=length):
            J=normalized(n,w)
            c=cycles(perm(n,w))
            assert all(k%4==2*(c-1)%4 for k in J)
            inverse=tuple(-g for g in reversed(w))
            assert perm(n,w+inverse)==list(range(n))
            for g in letters:
                assert normalized(n,(g,)+w+(-g,))==J
                conjugacies+=1
            for sign in (-1,1):
                stabilized=w+(sign*n,)
                assert normalized(n+1,stabilized)==J
                assert cycles(perm(n+1,stabilized))==c
                stabilizations+=1
            words+=1
print(f"TWZ10: {words} words, {conjugacies} conjugation checks, {stabilizations} signed Markov stabilization checks PASS")
