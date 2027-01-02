"""Finite models for orthogonal tree details and character wavelets."""
from fractions import Fraction as F
from itertools import product
from random import Random

checks=0
def check(c):
    global checks
    assert c
    checks+=1

# Tree with Q children at each step. Finite constants form the residual V_0.
rng=Random(1701)
for Q,depth in [(2,7),(3,5),(4,4),(5,3),(9,2)]:
    N=Q**depth
    for _ in range(10):
        f=[F(rng.randrange(-8,9),rng.randrange(1,6)) for x in range(N)]
        A=[]
        for n in range(depth+1):
            step=Q**(depth-n)
            avg=[sum(f[x:x+step],F(0))/step for x in range(0,N,step)]
            A.append([avg[x//step] for x in range(N)])
        W=[[b-a for a,b in zip(A[n],A[n+1])] for n in range(depth)]
        check([A[0][i]+sum(w[i] for w in W) for i in range(N)]==f)
        centered=[x-A[0][i] for i,x in enumerate(f)]
        check(sum(centered)==0)
        check([sum(w[i] for w in W) for i in range(N)]==centered)
        for w in W:
            check(sum(w)==0)

        check(sum(x*x for x in f)==sum(x*x for x in A[0])+sum(x*x for w in W for x in w))
        for n,w in enumerate(W):
            step=Q**(depth-n)
            for x in range(0,N,step):check(sum(w[x:x+step])==0)
            for v in W[:n]:check(sum(x*y for x,y in zip(w,v))==0)

# Root-of-unity polynomials mod Phi_{p^k}. Compute exact sums, not floats.
def cyc(p,k,exponents):
    N=p**k;m=N//p;deg=N-m
    a=[0]*N
    for e in exponents:a[e%N]+=1
    for i in range(m):
        t=a[deg+i]
        for j in range(p-1):a[i+j*m]-=t
    return tuple(a[:deg])

# Finite p-adic quotients (Z/p^k)^d with ball p^n and conductor
# of the finite pairing k. Normalization sqrt(s_n) kept symbolic.
for p,k,d in [(2,3,1),(3,3,1),(5,2,1),(2,2,2),(3,2,2),(2,1,3)]:
    N=p**k
    G=list(product(range(N),repeat=d))
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
    zero=(0,)*len(cyc(p,k,[]))
    for n in range(k):
        step=p**n
        L=p**(k-n-1);ann=p**(k-n)
        B=[x for x in G if all(t%step==0 for t in x)]
        reps=list(product(range(step),repeat=d))
        freqs=[tuple(L*x for x in r) for r in product(range(p),repeat=d) if any(r)]
        check(len(freqs)==p**d-1)
        for a in freqs:
            check(cyc(p,k,(dot(a,z) for z in B))==zero)
            for aa in freqs:
                s=cyc(p,k,(dot(sub(a,aa),z) for z in B))
                check(s==((len(B),)+(0,)*(len(zero)-1) if a==aa else zero))
        # Sample translated balls; compute direct Fourier sums vs formula.
        sample=reps if len(reps)<=4 else [reps[0],reps[1],reps[-1]]
        for b in sample:
            for a in freqs:
                for xi in G:
                    inside=all(t%ann==0 for t in sub(xi,a))
                    direct=cyc(p,k,(dot(a,z)-dot(xi,tuple(x+y for x,y in zip(b,z))) for z in B))
                    expected=cyc(p,k,[-dot(xi,b)]*len(B)) if inside else zero
                    check(direct==expected)
        for xi in G:
            in_shell=all(t%L==0 for t in xi) and not all(t%ann==0 for t in xi)
            count=sum(all(t%ann==0 for t in sub(xi,a)) for a in freqs)
            check(count==int(in_shell))
        # Fourier-side normalization: |B|/|G| times |B^perp| = 1.
        check(F(len(B),len(G))*sum(all(t%ann==0 for t in xi) for xi in G)==1)
print(f"{checks} exact finite-model checks PASS")
