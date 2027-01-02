"""Finite exact checks for cubic spline moment systems, boundary and energy."""
from fractions import Fraction as F
from math import factorial
n=0
def check(b):
    global n
    assert b
    n+=1
def ev(P,x,r=0):
    return sum(P[k]*F(factorial(k),factorial(k-r))*x**(k-r) for k in range(r,len(P)))
def solve(A,b):
    A=[list(map(F,row))+[F(v)] for row,v in zip(A,b)]
    for i in range(len(A)):
        k=next(k for k in range(i,len(A)) if A[k][i])
        A[k],A[i]=A[i],A[k];q=A[i][i];A[i]=[x/q for x in A[i]]
        for k in range(len(A)):
            if k!=i:
                q=A[k][i];A[k]=[x-q*y for x,y in zip(A[k],A[i])]
    return [row[-1] for row in A]
for x in [[F(0),F(1)],[F(0),F(1,8),F(1,2),F(1)],
          [F(0),F(1,20),F(1,7),F(3,5),F(4,5),F(1)]]:
    N=len(x)-1; h=[b-a for a,b in zip(x,x[1:])];H=max(h)
    for mode,P,K in [
            ('clamp',[0,0,0,1],0),('clamp',[1,2,-1,0,1],24),
            ('natural',[0,1,0,-2,1],24),
            ('periodic',[0,0,0,1,-3,3,-1],1080)]:
        P=list(map(F,P)); y=[ev(P,z) for z in x];D=[(y[i+1]-y[i])/h[i] for i in range(N)]
        A=[[F(0)]*(N+1) for _ in range(N+1)]; rhs=[F(0)]*(N+1)
        for i in range(1,N):
            A[i][i-1]=h[i-1];A[i][i]=2*(h[i-1]+h[i]);A[i][i+1]=h[i];rhs[i]=6*(D[i]-D[i-1])
        if mode=='natural':A[0][0]=A[N][N]=1
        elif mode=='clamp':
            A[0][0]=2*h[0];A[0][1]=h[0];rhs[0]=6*(D[0]-ev(P,x[0],1))
            A[N][N]=2*h[-1];A[N][N-1]=h[-1];rhs[N]=6*(ev(P,x[-1],1)-D[-1])
        else:
            A[N][N]=1;A[N][0]=-1
            A[0][0]+=2*(h[-1]+h[0]);A[0][N-1]+=h[-1];A[0][1]+=h[0]
            rhs[0]=6*(D[0]-D[-1])
        M=solve(A,rhs)
        check(max(abs(M[i]-ev(P,x[i],2)) for i in range(N+1))<=F(3,8)*K*H*H)
        for i in range(N):
            # Express cell cubic in u=x−x_i.
            coef=[y[i],D[i]-h[i]*(2*M[i]+M[i+1])/6,M[i]/2,(M[i+1]-M[i])/(6*h[i])]
            check(ev(coef,h[i])==y[i+1] and ev(coef,h[i],2)==M[i+1])
            if i+1<N:check(ev(coef,h[i],1)==D[i+1]-h[i+1]*(2*M[i+1]+M[i+2])/6)
            for k in range(21):
                u=h[i]*F(k,20)
                for r,C in [(0,F(1,16)),(1,F(1,4)),(2,F(1,2))]:
                    check(abs(ev(coef,u,r)-ev(P,x[i]+u,r))<=C*K*H**(4-r))
for k in range(-20,21):
    M=F(k,3)
    def e(u):return u*u-u+M*(u-u**3)/6
    check(5*e(F(1,3))-4*e(F(2,3))==F(-2,9))
print(f"TA-17: {n} exact assertions PASS")
