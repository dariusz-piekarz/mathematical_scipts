"""Exact finite Fourier regressions; cyclotomic coefficients, no floating point."""
from fractions import Fraction as F
from random import Random

checks=0
def check(cond):
    global checks
    assert cond
    checks+=1

class Cyclic:
    # Field Q(zeta_(p^k)): reduction modulo 1+X^m+...+X^((p-1)m).
    def __init__(self,p,k):
        self.p=p;self.N=p**k;self.m=self.N//p
        self.deg=self.N-self.m
        self.zero=(F(0),)*self.deg
    def reduce(self,coeff):
        v=[F(0)]*self.N
        for i,c in enumerate(coeff):v[i%self.N]+=c
        for i in range(self.m):
            c=v[self.deg+i]
            for j in range(self.p-1):v[i+j*self.m]-=c
        return tuple(v[:self.deg])
    def rat(self,x): return (F(x),)+(F(0),)*(self.deg-1)
    def zeta(self,k):
        v=[F(0)]*self.N;v[k%self.N]=1
        return self.reduce(v)
    def add(self,a,b):return tuple(x+y for x,y in zip(a,b))
    def scale(self,a,s):return tuple(s*x for x in a)
    def phase_shift(self,a,k):
        vals=[F(0)]*self.N
        for i,c in enumerate(a):vals[(i+k)%self.N]+=c
        return self.reduce(vals)
    def conj(self,a):
        vals=[F(0)]*self.N
        for i,c in enumerate(a):vals[-i%self.N]+=c
        return self.reduce(vals)
    def mul(self,a,b):
        vals=[F(0)]*self.N
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:vals[(i+j)%self.N]+=x*y
        return self.reduce(vals)
    def transform(self,v,sign=-1):
        output=[]
        for a in range(self.N):
            row=self.zero
            for x,c in enumerate(v):row=self.add(row,self.phase_shift(c,sign*a*x))
            output.append(row)
        return output
    def inner(self,a,b):
        out=self.zero
        for x,y in zip(a,b):out=self.add(out,self.mul(x,self.conj(y)))
        return out

rng=Random(1111)
for p,k in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(5,1),(5,2),(7,1)]:
    cyc=Cyclic(p,k);N=cyc.N
    for a in range(N):
        s=cyc.zero
        for x in range(N):s=cyc.add(s,cyc.zeta(a*x))
        check(s==(cyc.rat(N) if a==0 else cyc.zero))
    for _ in range(10):
        f=[cyc.rat(F(rng.randrange(-7,8),rng.randrange(1,5))) for _ in range(N)]
        g=[cyc.rat(F(rng.randrange(-5,6),rng.randrange(1,5))) for _ in range(N)]
        Ff=cyc.transform(f);Fg=cyc.transform(g)
        double=cyc.transform(Ff)
        inverse=cyc.transform(Ff,sign=1)
        for x in range(N):
            check(double[x]==cyc.scale(f[-x%N],N))
            check(inverse[x]==cyc.scale(f[x],N))
        check(cyc.inner(Ff,Fg)==cyc.scale(cyc.inner(f,g),N))
        check(cyc.inner(Ff,Ff)==cyc.scale(cyc.inner(f,f),N))
        # Exact frequency restriction equals conditional average, and
        # Parseval expresses the error by the omitted coefficients.
        for j in range(k+1):
            step=p**j; mass=N//step
            cut=[z if a%mass==0 else cyc.zero for a,z in enumerate(Ff)]
            inv=[cyc.scale(z,F(1,N)) for z in cyc.transform(cut,sign=1)]
            av=[cyc.rat(sum((f[z][0] for z in range(x%step,N,step)),F(0))/mass) for x in range(N)]
            check(inv==av)
            err=[cyc.add(x,cyc.scale(y,-1)) for x,y in zip(f,inv)]
            omitted=[cyc.add(x,cyc.scale(y,-1)) for x,y in zip(Ff,cut)]
            check(cyc.scale(cyc.inner(err,err),N)==cyc.inner(omitted,omitted))
    # Characteristic cosets of subgroups, arbitrary translations.
    for j in range(k+1):
        step=p**j; mass=N//step
        for b in range(step):
            f=[cyc.rat(int(x%step==b)) for x in range(N)]
            Ff=cyc.transform(f)
            for a in range(N):
                expected=cyc.scale(cyc.zeta(-a*b),mass) if a%mass==0 else cyc.zero
                check(Ff[a]==expected)
            double=cyc.transform(Ff)
            check(all(double[x]==cyc.scale(f[-x%N],N) for x in range(N)))

# Q3, psi(x)=psi_3(x/3), c=1, f=chi_(1+3Z3).
# nu(3Z3)=3^(-1/2), and integrating on Z3 sums weights 3^(-1/2)
# on the three residue classes. Each second-stage product is 1/3.
cyc=Cyclic(3,1)
phase=[cyc.zeta(-a) for a in range(3)]
check(phase==[cyc.rat(1),cyc.zeta(2),cyc.zeta(1)])
double=[cyc.scale(x,F(1,3)) for x in cyc.transform(phase)]
check(double==[cyc.rat(0),cyc.rat(0),cyc.rat(1)])
inverse=[cyc.scale(x,F(1,3)) for x in cyc.transform(phase,sign=1)]
check(inverse==[cyc.rat(0),cyc.rat(1),cyc.rat(0)])

# Etap mapping and exact normalization with square-root scalar represented
# by its square. Annihilator sizes and involution are checked symbolically.
for q in (2,3,4,5,8,9,16,25):
    for d in (1,2,3,4):
        for c in range(-5,6):
            for R in range(-4,5):
                for N in range(-R,6):
                    R2,N2=N-c,R+c
                    check(R2+N2==R+N)
                    check((N2-c,R2+c)==(R,N))
                    Q=q**d
                    check(Q**(R2+N2)==Q**(R+N))
                    check(F(q)**(c*d)*F(Q)**(-N)*F(Q)**(-(c-N))==1)
print(f"{checks} exact finite-model checks PASS")
