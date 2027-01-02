"""Finite exact convolution and rational transform checks."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
n=0
def check(c):
    global n
    assert c
    n+=1
def cv(a,b):
    return tuple(sum(a[i]*b[j-i] for i in range(len(a)) if 0<=j-i<len(b)) for j in range(len(a)+len(b)-1))
def norm(a):return sum(map(abs,a))
vs=list(product((-1,0,1),repeat=3))
for a,b in product(vs,repeat=2):
    check(cv(a,b)==cv(b,a))
    check(norm(cv(a,b))<=norm(a)*norm(b))
    for c in vs:check(cv(cv(a,b),c)==cv(a,cv(b,c)))
    # geometric discrete weight w^j commutes with convolution
    for w in (Q(1,2),Q(2),Q(1)):
        aw=tuple(x*w**j for j,x in enumerate(a));bw=tuple(x*w**j for j,x in enumerate(b))
        check(cv(aw,bw)==tuple(x*w**j for j,x in enumerate(cv(a,b))))
# Exact polynomial convolution factors of exponentials.
for c in range(1,6):
    for k in range(1,10):
        for t in (Q(i,3) for i in range(13)):
            check(Q(c**(k+1),factorial(k-1))*t**k/k==Q(c**(k+1),factorial(k))*t**k)
# Laplace rational formulas, real positive halfline samples.
for z in (Q(i,8) for i in range(1,101)):
    K=Q(1,2)/(z+1)+1/(z+2)
    R=K/(1-K)
    check(R==Q(4,3)/z+Q(1,6)/(z+Q(3,2)))
    check(R==K+K*R)
    check(R/z==Q(4,3)/z**2+Q(1,9)*(1/z-1/(z+Q(3,2))))
    for c,b,l in product(range(1,4),range(1,4),range(-2,3)):
        if z+b-c*l<=0: continue
        K=Q(c)/(z+b)
        check(K/(1-l*K)==Q(c)/(z+b-c*l))
print(f'RC-06: {n} exact checks PASS')
