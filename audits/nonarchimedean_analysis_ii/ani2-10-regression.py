"""Finite exact regressions for ANI2-10. Cyclic digit models, not proofs of LF limits."""
from fractions import Fraction as F
from random import Random

checks=0
def check(cond):
    global checks
    assert cond
    checks+=1

def projection(f,q,J,j):
    # model D_-J/D_J: subgroup D_-j consists of multiples of q^(J-j);
    # cosets of D_j are residues mod q^(J+j).
    size=q**(2*J)
    period=q**(J+j)
    mask=q**(J-j)
    sums=[F(0)]*period
    for i,x in enumerate(f):
        sums[i%period]+=x
    width=size//period
    return [sums[i%period]/width if i%mask==0 else F(0)
            for i in range(size)]

def verify_stage(f,q,J,j):
    size=q**(2*J)
    period=q**(J+j)
    mask=q**(J-j)
    check(all(f[i]==0 for i in range(size) if i%mask))
    check(all(f[i]==f[(i+period)%size] for i in range(size)))
    check(sum(1 for i in range(period) if i%mask==0)==q**(2*j))

rng=Random(1010)
for q,J in [(2,4),(3,3),(4,2),(5,2),(7,1),(9,1)]:
    size=q**(2*J)
    for _ in range(22):
        f=[F(rng.randrange(-11,12),rng.randrange(1,8)) for i in range(size)]
        g=[F(rng.randrange(-7,8),rng.randrange(1,6)) for i in range(size)]
        stages=[projection(f,q,J,j) for j in range(J+1)]
        for j in range(J+1):
            fj=stages[j]
            gj=projection(g,q,J,j)
            verify_stage(fj,q,J,j)
            check(projection(fj,q,J,j)==fj)
            check(projection([x+y for x,y in zip(f,g)],q,J,j)==[x+y for x,y in zip(fj,gj)])
            check(max(map(abs,fj))<=max(map(abs,f)))
            for r in (1,2,3,4):
                check(sum(abs(x)**r for x in fj)<=sum(abs(x)**r for x in f))
            for k in range(J+1):
                check(projection(fj,q,J,k)==stages[min(j,k)])
                check(projection(stages[k],q,J,j)==stages[min(j,k)])
            verify_stage([x*y for x,y in zip(fj,gj)],q,J,j)
            # Modulation by a phase trivial on D_j: exact pair of (amplitude,phase)
            # on finite cyclic group, no floating exponential.
            period=q**(J+j)
            param=rng.randrange(period)
            modulated=[(fj[i], F(param*i,period)%1) for i in range(size)]
            for i in range(size):
                a,ph=modulated[i]
                b,other=modulated[(i+period)%size]
                check(a==b and (a==0 or ph==other))
        check(stages[J]==f)

# Exact general stage count and refinement for rectangular indices.
for q,J in [(2,4),(3,3),(4,2),(5,2)]:
    size=q**(2*J)
    for R in range(-J,J+1):
        for N in range(-R,J+1):
            period=q**(J+N)
            mask=q**(J-R)
            atoms=[i for i in range(period) if i%mask==0]
            check(len(atoms)==q**(R+N))
            seen=set()
            for a in atoms:
                C=set(range(a,size,period))
                check(not seen.intersection(C))
                seen.update(C)
                check(len(C)==size//period)
            check(seen=={i for i in range(size) if i%mask==0})
            if N<J:
                finer=q**(J+N+1)
                for a in atoms:
                    check(sum(b%mask==0 for b in range(a,finer,period))==q)

# Exact min-max endpoint obstruction and weighted-coordinate witness.
for z in [F(i,j) for j in range(1,11) for i in range(-20,21)]:
    check(max(abs(z),abs(1-z))>=F(1,2))
check(max(abs(F(1,2)),abs(1-F(1,2)))==F(1,2))
for k in range(1,201):
    val=F((-1)**k,k+1)
    w=max(F(1),F(k)/abs(val))
    check(w*abs(val)>=k)
# Finite weight domination used in joint continuity proof.
for N in range(1,18):
    for _ in range(25):
        a=[[F(rng.randrange(0,40),rng.randrange(1,9)) for j in range(N)] for i in range(N)]
        w=[max([F(1)]+[a[i][j] for i in range(k+1) for j in range(k+1)]) for k in range(N)]
        x=[F(rng.randrange(-7,8),rng.randrange(1,8)) for i in range(N)]
        y=[F(rng.randrange(-7,8),rng.randrange(1,8)) for i in range(N)]
        check(all(a[i][j]<=w[i]*w[j] for i in range(N) for j in range(N)))
        check(sum((a[i][j]*abs(x[i])*abs(y[j]) for i in range(N) for j in range(N)),F(0))<=sum((w[i]*abs(x[i]) for i in range(N)),F(0))*sum((w[j]*abs(y[j]) for j in range(N)),F(0)))
print(f"{checks} exact finite-model checks PASS")
