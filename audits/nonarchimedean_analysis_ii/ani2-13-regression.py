"""Exact radial Fourier profiles, with selfdual scale represented symbolically."""
from fractions import Fraction as F
from random import Random

checks=0
def check(cond):
    global checks
    assert cond
    checks+=1

def mass(Q,j): return F(Q)**(-j)
def weight(Q,j):return (1-F(1,Q))*mass(Q,j)
def shell(Q,c,n,k):
    return mass(Q,n)*int(k>=c-n)-mass(Q,n+1)*int(k>=c-n-1)

rng=Random(1313)
for q in (2,3,4,5,7,9):
    for d in (1,2,3):
        Q=q**d
        for c in (-4,-1,0,1,3):
            for n in range(-5,6):
                for k in range(-9,10):
                    T=c-k
                    expected=weight(Q,n) if n>=T else (-mass(Q,T) if n==T-1 else F(0))
                    check(shell(Q,c,n,k)==expected)
            for _ in range(10):
                lo=rng.randrange(-5,1);hi=rng.randrange(1,6)
                f={n:F(rng.randrange(-9,10),rng.randrange(1,7)) for n in range(lo,hi+1)}
                constant=sum((u*weight(Q,n) for n,u in f.items()),F(0))
                L=c-hi-1;U=c-lo
                def v(k):
                    if k<L:return F(0)
                    if k>=U:return constant
                    T=c-k
                    return sum((u*weight(Q,n) for n,u in f.items() if n>=T),F(0))-mass(Q,T)*f.get(T-1,F(0))
                for k in range(L-2,U+3):
                    direct=sum((u*shell(Q,c,n,k) for n,u in f.items()),F(0))
                    check(v(k)==direct)
                # F_mu has scale factor s omitted; s^2=Q^c.
                # Constant high-index tail contributes mass(D_U)*abs(C)^2.
                norm2=sum((abs(v(k))**2*weight(Q,k) for k in range(L,U)),F(0))+abs(constant)**2*mass(Q,U)
                check(F(Q)**c*norm2==sum((abs(u)**2*weight(Q,n) for n,u in f.items()),F(0)))
                # Second radial transform: calculate infinite constant tail exactly.
                for k in range(lo-2,hi+3):
                    T=c-k
                    tail=sum((v(j)*weight(Q,j) for j in range(max(T,L),U)),F(0))
                    tail+=constant*mass(Q,max(T,U))
                    second=tail-mass(Q,T)*v(T-1)
                    check(F(Q)**c*second==f.get(k,F(0)))
            # Integer alpha with alpha+d>0, including zero and negatives.
            for alpha in range(1-d,5):
                beta=alpha+d;ratio=F(q)**(-beta)
                for m in range(-3,4):
                    constant=(1-F(1,Q))*ratio**m/(1-ratio)
                    for k in range(-7,8):
                        T=c-k
                        lower=max(T,m)
                        formula=(1-F(1,Q))*ratio**lower/(1-ratio)
                        if T>m:formula-=mass(Q,T)*F(q)**(-alpha*(T-1))
                        closed=constant if T<=m else (1-F(q)**alpha)*ratio**T/(1-ratio)
                        check(formula==closed)
                        # Exact p-norm tail with selfdual scale factored out.
                        if k==0:
                            A=(1-F(q)**alpha)/(1-ratio)
                            for pp in (1,2,3,4):
                                gamma=pp*beta-d
                                if alpha and gamma>0:
                                    terms=lambda T: abs(A)**pp*ratio**(pp*T)*weight(Q,c-T)
                                    Cnorm=abs(A)**pp*(1-F(1,Q))*F(Q)**(-c)
                                    capT=m+7
                                    partial=sum((terms(T) for T in range(m+1,capT)),F(0))
                                    exact=Cnorm*F(q)**(-(m+1)*gamma)/(1-F(q)**(-gamma))
                                    tail=Cnorm*F(q)**(-capT*gamma)/(1-F(q)**(-gamma))
                                    check(partial+tail==exact)
                                elif alpha and gamma<=0:
                                    check(F(q)**(-gamma)>=1 and A!=0)
                                else:
                                    check(A==0)
                        # direct finite shell sum + exact tail
                        cap=max(T,m)+6
                        direct=sum((F(q)**(-alpha*n)*shell(Q,c,n,k) for n in range(m,cap)),F(0))
                        direct+=(1-F(1,Q))*ratio**cap/(1-ratio)
                        check(direct==closed)
# Nonzero conductor Q3 shell: normalize transform by s=sqrt(3).
check(shell(3,1,0,1)==F(2,3))
check(shell(3,1,0,0)==-F(1,3))
check(shell(3,1,0,-1)==0)
# Q2 alpha=1, c=0, m=0, y=1/2.
check((1-F(1,2))*F(1,4)/(1-F(1,4))-F(1,2)==-F(1,3))
# Critical L^2 example: Q_2^2, c=m=0, alpha=-1; all squared shell
# contributions equal 3/4 on the respective infinite tails.
check((1-F(1,4))/(1-F(1,2))==F(3,2))
for T in range(1,21):
    check(F(2)**(2*T)*weight(4,T)==F(3,4))
    check(F(2)**(-2*T)*weight(4,-T)==F(3,4))
    check((1-F(1,2))*F(2)**(-T)/(1-F(1,2))==F(2)**(-T))
print(f"{checks} exact finite-model checks PASS")
