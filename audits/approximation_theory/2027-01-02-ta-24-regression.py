"""Finite exact checks for widths and constant-diagonal orthogonal projections."""
from fractions import Fraction as F
n=0
def check(b):
    global n
    assert b
    n+=1
# Sylvester Hadamard matrices supply concrete rational projections at power-of-two dimensions.
H=[[1]]
for k in range(5):
    N=len(H)
    for r in range(N+1):
        P=[[F(sum(H[i][j]*H[l][j] for j in range(r)),N) for l in range(N)] for i in range(N)]
        for i in range(N):
            check(P[i][i]==F(r,N))
            check(sum((F(int(i==j))-P[i][j])**2 for j in range(N))==1-F(r,N))
            for j in range(N):
                check(P[i][j]==P[j][i])
                check(sum(P[i][l]*P[l][j] for l in range(N))==P[i][j])
        check(sum(P[i][i] for i in range(N))==r)
    H=[a+a for a in H]+[a+[-x for x in a] for a in H]
# Coordinate projections on ellipsoids: finite exact lower/upper certificates.
for N in range(1,21):
    axes=[F(1,j+1) for j in range(N)]
    for r in range(N):
        for i,a in enumerate(axes):
            e=a if i>=r else 0
            check(e<=axes[r])
        check(axes[r]>0)
# Quadratic trace identity for projections with unequal diagonals.
for t in range(1,20):
    q=F(t,11);a=(1-q*q)/(1+q*q);b=2*q/(1+q*q)
    P=[[a*a,a*b],[a*b,b*b]]
    check(sum(P[i][i] for i in range(2))==1)
    check(sum((1-P[i][i]) for i in range(2))==1)
    check(max(1-P[i][i] for i in range(2))>=F(1,2))
print(f"TA-24: {n} exact assertions PASS")
