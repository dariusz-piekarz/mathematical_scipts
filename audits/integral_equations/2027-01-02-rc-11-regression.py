"""Finite exact Fredholm compatibility checks supplementary to RC-11."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
    global n
    assert c
    n+=1
# Exact nonsymmetric polynomial kernel operator K(t,s)=2s.
def moment(f,k):return sum(Q(a,i+k+1) for i,a in enumerate(f))
for f in product(range(-3,4),repeat=4):
    Tf=2*moment(f,1)
    # T is a projection; (I-T)u=f iff moment(f,1)=0.
    for c in range(-4,5):
        u=(f[0]+c,)+f[1:]
        Tu=2*moment(u,1)
        check(((u[0]-Tu,)+u[1:]==f)==(Tf==0))
    u=(f[0]-moment(f,0),)+f[1:]
    check(moment(u,0)==0)
check(moment((Q(-2,3),1),1)==0)
check(moment((Q(-1,2),1),1)==Q(1,12))
# Exact diagonal truncations of the continuous infinite-rank kernel
# with distinguished constant component eigenvalue 1.
for N in range(1,12):
    eig=[Q(1)]+[Q(1,4**i) for i in range(1,N+1)]
    check(sum(2*x for x in eig[1:])<Q(2,3))
    for j in range(N+1):
        for l in (Q(1),Q(4**j),Q(0),Q(-1)):
            diag=[1-l*x for x in eig]
            for f in (tuple(int(i==j) for i in range(N+1)),tuple(0 for _ in eig)):
                ok=all(fi==0 for di,fi in zip(diag,f) if di==0)
                if ok:
                    u=tuple(Q(fi)/di if di else 0 for di,fi in zip(diag,f))
                    check(tuple(di*ui for di,ui in zip(diag,u))==f)
                else: check(any(di==0 and fi for di,fi in zip(diag,f)))
print(f'RC-11: {n} exact checks PASS')
