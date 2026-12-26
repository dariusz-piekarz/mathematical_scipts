"""Finite Euler and Seifert form consistency checks."""
from random import Random
import numpy as np
import sympy as sp

rng=Random(5501)
# Seifert oriented braid smoothing of standard 2 and 3 strand examples.
for strands, word, boundary, genus in [(2,[1,1,1],1,1),
                                      (3,[1,-2,1,-2],1,1),
                                      (2,[1,1],2,0)]:
    perm=list(range(strands))
    for k in word:
        i=abs(k)-1
        perm[i],perm[i+1]=perm[i+1],perm[i]
    seen=set();cycles=0
    for i in range(strands):
        if i not in seen:
            cycles+=1
            while i not in seen:
                seen.add(i);i=perm[i]
    assert cycles==boundary
    assert 2-boundary-strands+len(word)==2*genus

for g in range(1,5):
    n=2*g
    J=sp.BlockMatrix([[sp.zeros(g),sp.eye(g)],[-sp.eye(g),sp.zeros(g)]]).as_explicit()
    for _ in range(30):
        V=sp.zeros(n)
        for i in range(n):
            V[i,i]=rng.randint(-3,3)
            for j in range(i+1,n):
                V[i,j]=rng.randint(-3,3)
                V[j,i]=V[i,j]-J[i,j]
        assert V-V.T==J
        P=sp.eye(n)
        for k in range(8):
            i,j=rng.sample(range(n),2)
            P[:,j]+=rng.choice((-1,1))*P[:,i]
        W=P.T*V*P
        assert W-W.T==P.T*J*P
        assert (W-W.T).det()==1
        assert (-V.T)-(-V.T).T==J
        assert (-V.T)+(-V.T).T==-(V+V.T)
        assert V.T+V==V+V.T

# Example smooth nonnegative speeds with cutoff, sum 1.
def smooth(x):
    return np.exp(-1/np.maximum(x,1e-300))*(x>0)
x=np.linspace(0,1,1001)
a=smooth(x-.2)
b=smooth(.8-x)
a,b=a/(a+b),b/(a+b)
assert np.all(a+b>0)
assert np.all(a[:100]==0) and np.all(b[-100:]==0)
assert (np.sum(a[1:] + a[:-1])>0 and np.sum(b[1:] + b[:-1])>0)
print("TWZ05: 3 braid Euler counts, 120 integral Seifert form congruences, 1001 collar-speed samples PASS")
