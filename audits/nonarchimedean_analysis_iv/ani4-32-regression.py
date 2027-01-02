"""Finite models: diagonal restriction identity, norm scaling,
and functorial equalizer gluing under matching covers."""
from random import Random
from fractions import Fraction
r=Random(32)
checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
# Over Q, restriction to S=T and subsequent nonzero scaling
# detects the same polynomial kernel; finite analogue of Tate injection.
for _ in range(15000):
    coeff={(i,j):r.randrange(-8,9) for i in range(5) for j in range(5)}
    diag=[sum(c for (i,j),c in coeff.items() if i+j==k) for k in range(9)]
    scale=Fraction(1,r.choice((2,3,5,7,11))**r.randrange(1,6))
    sub=[sum(c*scale**(i+j) for (i,j),c in coeff.items() if i+j==k) for k in range(9)]
    eq(sub,[c*scale**k for k,c in enumerate(diag)])
    eq(all(x==0 for x in diag),all(x==0 for x in sub))
    # Force exact cancellation in the diagonal using S-T.
    cancel={}
    for (i,j),c in coeff.items():
        cancel[i+1,j]=cancel.get((i+1,j),0)+c
        cancel[i,j+1]=cancel.get((i,j+1),0)-c
    eq(all(sum(c for (i,j),c in cancel.items() if i+j==k)==0 for k in range(10)),True)
# Two equivalent (finite combinatorial) bases and their Cech equalizers.
for _ in range(10000):
    n=r.randrange(1,20)
    points=set(range(n))
    A=[{i for i in points if r.randrange(2)} for _ in range(5)]
    A.append(points-set.union(*A))
    bij=list(points);r.shuffle(bij)
    B=[{bij[i] for i in u} for u in A]
    eq(set.union(*B),points)
    for i in range(len(A)):
        for j in range(i):
            eq({bij[k] for k in A[i]&A[j]}, B[i]&B[j])
    f={i:r.randrange(17) for i in points}
    g={bij[i]:f[i] for i in points}
    glued={}
    for u in B:
        for i in u:glued[i]=g[i]
    eq(glued,g)
# Finite consistent atlas gluing: local point copies recover exactly one
# point per equivalence class, and common refinement preserves overlaps.
for _ in range(5000):
    X=set(range(r.randrange(1,20)))
    A=[{i for i in X if r.randrange(2)} for j in range(4)]
    B=[{i for i in X if r.randrange(2)} for j in range(5)]
    A.append(X-set.union(*A)); B.append(X-set.union(*B))
    copies={(j,i) for j,U in enumerate(A) for i in U}
    classes=[{(j,i) for j,U in enumerate(A) if i in U} for i in X]
    eq(set.union(*classes),copies)
    eq(sum(map(len,classes)),len(copies))
    eq(all(len({j for j,i in C})==len(C) for C in classes),True)
    eq(set.union(*(U&V for U in A for V in B)),X)
    i,j=r.randrange(len(A)),r.randrange(len(A))
    eq(set.union(*(A[i]&A[j]&V for V in B)),A[i]&A[j])
print(f'{checks} exact assertions PASS')
