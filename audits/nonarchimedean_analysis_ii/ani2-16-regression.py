"""Finite models for coherent distribution values and Fourier transposition."""
from fractions import Fraction as F
from random import Random

checks=0
def check(cond):
    global checks
    assert cond
    checks+=1

rng=Random(1616)
for Q,depth in [(2,5),(3,4),(4,3),(5,3),(9,2)]:
    N=Q**depth
    for _ in range(25):
        t=[F(rng.randrange(-15,16),rng.randrange(1,8)) for i in range(N)]
        for n in range(depth+1):
            width=Q**(depth-n)
            masses=[sum(t[i:i+width],F(0)) for i in range(0,N,width)]
            phases=[(1 if a>0 else -1 if a<0 else 0) for a in masses]
            check(sum(a*z for a,z in zip(masses,phases))==sum(map(abs,masses)))
            # At finer levels normalized ball averaging preserves coarse tests.
            regular=[a/width for a in masses for _ in range(width)]
            check(sum(regular)==sum(t))
            if n<depth:
                kids=width//Q
                next_masses=[sum(t[i:i+kids],F(0)) for i in range(0,N,kids)]
                for j,a in enumerate(masses):check(a==sum(next_masses[j*Q:(j+1)*Q]))
            vals=[F(rng.randrange(-9,10),rng.randrange(1,5)) for _ in masses]
            test=[vals[i//width] for i in range(N)]
            check(sum(x*y for x,y in zip(t,test))==sum(x*y for x,y in zip(masses,vals)))
            check(sum(x*y for x,y in zip(regular,test))==sum(x*y for x,y in zip(t,test)))
            if n<depth: check(sum(map(abs,masses))<=sum(map(abs,next_masses)))
# Compactly supported non-measure sequence of differences: on a finite tree
# distinct disjoint cylinders have masses j, and cancellation at 0.
for p in (2,3,5):
    N=p**5
    t=[0]*N
    for j in range(1,5):t[p**j]+=j;t[0]-=j
    check(sum(t)==0)
    for j in range(1,5):
        mod=p**(j+1)
        check(sum(t[x] for x in range(N) if (x-p**j)%mod==0)==j)

# Cyclotomic arithmetic for finite Z/p^k (all coefficients exact).
class Ring:
    def __init__(self,p,k):
        self.p=p;self.N=p**k;self.m=self.N//p;self.deg=self.N-self.m
        self.zero=(F(0),)*self.deg
    def reduced(self,v):
        x=[F(0)]*self.N
        for i,c in enumerate(v):x[i%self.N]+=c
        for i in range(self.m):
            t=x[self.deg+i]
            for j in range(self.p-1):x[i+j*self.m]-=t
        return tuple(x[:self.deg])
    def rat(self,x):return (F(x),)+(F(0),)*(self.deg-1)
    def shift(self,a,k):
        v=[F(0)]*self.N
        for i,c in enumerate(a):v[(i+k)%self.N]+=c
        return self.reduced(v)
    def add(self,a,b):return tuple(x+y for x,y in zip(a,b))
    def scale(self,a,s):return tuple(x*s for x in a)
    def mul(self,a,b):
        v=[F(0)]*self.N
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:v[(i+j)%self.N]+=x*y
        return self.reduced(v)
    def dft(self,f,w=F(1)):
        out=[]
        for a in range(self.N):
            x=self.zero
            for y,c in enumerate(f):x=self.add(x,self.shift(c,-a*y))
            out.append(self.scale(x,w))
        return out
    def pair(self,t,f):
        v=self.zero
        for a,b in zip(t,f):v=self.add(v,self.mul(a,b))
        return v

for p,k in [(2,2),(2,3),(2,4),(3,1),(3,2),(5,1),(5,2)]:
    R=Ring(p,k);N=R.N;w=F(1,N)
    for _ in range(12):
        t=[R.rat(F(rng.randrange(-5,6),rng.randrange(1,5))) for _ in range(N)]
        f=[R.rat(F(rng.randrange(-7,8),rng.randrange(1,5))) for _ in range(N)]
        Ft=R.dft(t,w);Ff=R.dft(f,w)
        check(R.pair(Ft,f)==R.pair(t,Ff))
        b=rng.randrange(N)
        tau=[t[(x-b)%N] for x in range(N)]
        modulated=[R.shift(t[x],b*x) for x in range(N)]
        check(R.dft(tau,w)==[R.shift(Ft[x],-b*x) for x in range(N)])
        check(R.dft(modulated,w)==[Ft[(x-b)%N] for x in range(N)])
        # regular T*f has distribution coefficients w times convolution values.
        conv=[]
        for x in range(N):
            a=R.zero
            for y in range(N):a=R.add(a,R.mul(t[y],f[(x-y)%N]))
            conv.append(R.scale(a,w))
        check(R.dft(conv,w)==[R.mul(x,y) for x,y in zip(Ft,Ff)])
        # T*phi tested against a third test, interchange finite linear sum.
        g=[R.rat(F(rng.randrange(-3,4),2)) for _ in range(N)]
        adj=[]
        for y in range(N):
            a=R.zero
            for x in range(N):a=R.add(a,R.mul(g[x],f[(x-y)%N]))
            adj.append(R.scale(a,w))
        check(R.pair(conv,g)==R.pair(t,adj))
    for a in range(N):
        delta=[R.rat(int(x==a)) for x in range(N)]
        # transformed function is the phase, transformed distribution mass w*phase
        check(R.dft(delta,w)==[R.scale(R.shift(R.rat(1),-a*x),w) for x in range(N)])
        # symbolic scale: with w=1/sqrt(N), F^2=J. Strip w in both DFTs.
        check(R.dft(R.dft(delta))==[R.rat(N*int((x+a)%N==0)) for x in range(N)])
print(f"{checks} exact finite-model checks PASS")
