from math import gcd,isqrt
from itertools import product

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

for k,m,R in [(2,4,{0,1}),(2,8,{0,1,4}),(2,16,{0,1,4,9}),
              (3,9,{0,1,8}),(4,16,{0,1})]:
    check({pow(x,k,m) for x in range(m)}==R)
check({(a**3+b**3+c**3)%9 for a,b,c in product(range(9),repeat=3)}=={0,1,2,3,6,7,8})
for p in range(3,80,4):
    if not prime(p):
        continue
    for x,y in product(range(p),repeat=2):
        check(((x*x+y*y)%p==0)==(x==0 and y==0))
for x,y in product(range(16),repeat=2):
    if (x**4+y**4)%16==0:
        check(x%2==y%2==0)

def vp(n,p):
    if n==0:
        return float("inf")
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

for p in (2,3,5,7):
    for a,b,c in product(range(-7,8),repeat=3):
        v=[vp(x,p) for x in (a,b,c)]
        m=min(v)
        if v.count(m)==1:
            check(vp(a+b+c,p)==m)

# Exhaustive small positive Markov triples, then check every descent step.
def markov(x,y,z):
    return x*x+y*y+z*z==3*x*y*z

def descend(xs):
    count=0
    xs=tuple(sorted(xs))
    while xs!=(1,1,1):
        x,y,z=xs
        zp=3*x*y-z
        check(zp>0 and markov(x,y,zp))
        old=sum(xs)
        xs=tuple(sorted((x,y,zp)))
        check(sum(xs)<old)
        count+=1
    return count

found=[]
for x in range(1,101):
    for y in range(x,101):
        disc=(3*x*y)**2-4*(x*x+y*y)
        if disc<0 or isqrt(disc)**2!=disc:
            continue
        for sign in (-1,1):
            t=3*x*y+sign*isqrt(disc)
            if t%2:
                continue
            z=t//2
            if z>=y:
                check(markov(x,y,z))
                descend((x,y,z))
                found.append((x,y,z))
check((2,5,29) in found)
# Every modulus in a moderate range has a root; verify prime-power cases too.
def F(x):
    return (x*x-13)*(x*x-17)*(x*x-221)
for m in range(1,1001):
    check(any(F(x)%m==0 for x in range(m)))
for p in range(2,81):
    if not prime(p):
        continue
    e=1
    while p**e<=3000:
        q=p**e
        square={x*x%q for x in range(q)}
        check(any(a%q in square for a in (13,17,221)))
        e+=1
check(all(isqrt(a)**2!=a for a in (13,17,221)))
print(f"TL-21: {checks} exact checks PASS")
