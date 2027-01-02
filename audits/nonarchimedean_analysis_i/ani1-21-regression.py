"""Exact finite-field / F_q[t] checks for the additive and digit bases."""
from itertools import product
from random import Random

checks=0
def check(c):
    global checks
    assert c
    checks+=1

class Field:
    def __init__(self,q):
        self.q=q
    def add(self,a,b):
        return a^b if self.q==4 else (a+b)%self.q
    def neg(self,a):
        return a if self.q==4 else (-a)%self.q
    def mul(self,a,b):
        if self.q!=4:return a*b%self.q
        # F4 = F2[u]/(u^2+u+1), binary coefficient encoding.
        c=0
        while b:
            if b&1:c^=a
            a<<=1
            if a&4:a^=7
            b>>=1
        return c
    def pow(self,a,n):
        b=1
        while n:
            if n&1:b=self.mul(b,a)
            a=self.mul(a,a);n//=2
        return b
    def inv(self,a):
        assert a
        return self.pow(a,self.q-2)

def trim(x):
    x=list(x)
    while x and x[-1]==0:x.pop()
    return tuple(x)

class Polys:
    def __init__(self,f):self.f=f
    def add(self,a,b):
        return trim(self.f.add(a[i] if i<len(a) else 0,b[i] if i<len(b) else 0)
                    for i in range(max(len(a),len(b))))
    def neg(self,a):return trim(self.f.neg(x) for x in a)
    def sub(self,a,b):return self.add(a,self.neg(b))
    def mul(self,a,b):
        if not a or not b:return ()
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:c[i+j]=self.f.add(c[i+j],self.f.mul(x,y))
        return trim(c)
    def pow(self,a,n):
        b=(1,)
        while n:
            if n&1:b=self.mul(b,a)
            a=self.mul(a,a);n//=2
        return b
    def shift(self,a,n):return (0,)*n+a if a else ()
    def v(self,a):return next((i for i,x in enumerate(a) if x),float('inf'))
    def red(self,a,b,shift=0):
        """Residue of t^shift*a/b, only for integral inputs."""
        i,j=self.v(a),self.v(b)
        check(b and i+shift>=j)
        if i+shift>j:return 0
        return self.f.mul(a[i],self.f.inv(b[j]))

def Tpow(n):return (0,)*n+(1,)
def W(n,q):
    s=0
    while n:n//=q;s+=n
    return s
def digits(n,q,h):
    return [(n//q**i)%q for i in range(h)]
def rank(A,f):
    B=[list(row) for row in A];r=0
    for j in range(len(B[0])):
        i=next((k for k in range(r,len(B)) if B[k][j]),None)
        if i is None:continue
        B[i],B[r]=B[r],B[i]
        inv=f.inv(B[r][j]);B[r]=[f.mul(k,inv) for k in B[r]]
        for k in range(r+1,len(B)):
            u=f.neg(B[k][j])
            if u:B[k]=[f.add(v,f.mul(u,w)) for v,w in zip(B[k],B[r])]
        r+=1
        if r==len(B):break
    return r
def sparse_mul(A,B,P):
    C={}
    for i,x in A.items():
        for j,y in B.items():
            C[i+j]=P.add(C.get(i+j,()),P.mul(x,y))
    return {i:x for i,x in C.items() if x}
def sparse_pow(A,n,P):
    B={0:(1,)}
    while n:
        if n&1:B=sparse_mul(B,A,P)
        A=sparse_mul(A,A,P);n//=2
    return B
def evaluate(A,x,P):
    out=()
    for i,a in A.items():out=P.add(out,P.mul(a,P.pow(x,i)))
    return out

rng=Random(21)
for q in (2,3,4,5):
    f=Field(q);P=Polys(f)
    # Construct C_j through the additive recursion, independently check
    # roots and direct product in the polynomial ring in two variables.
    maxj=3 if q<=3 else 2
    C=[{1:(1,)}];D=[]
    for j in range(maxj+1):
        dj=evaluate(C[j],Tpow(j),P)
        D.append(dj)
        check(P.v(dj)==W(q**j,q))
        check(max(C[j])==q**j and C[j][q**j]==(1,))
        direct={0:(1,)}
        for a in product(range(q),repeat=j):
            z=trim(a)
            direct=sparse_mul(direct,{0:P.neg(z),1:(1,)},P)
            check(not evaluate(C[j],z,P))
        check(direct==C[j])
        if j<maxj:
            # qth power is Frobenius on F_q[t][X].
            Q={i*q:P.pow(a,q) for i,a in C[j].items()}
            scal=P.pow(dj,q-1)
            for i,a in C[j].items():
                Q[i]=P.sub(Q.get(i,()),P.mul(scal,a))
            C.append({i:a for i,a in Q.items() if a})
    for j in range(maxj+1):
        for _ in range(80):
            x=trim(rng.choices(range(q),k=maxj+3))
            y=trim(rng.choices(range(q),k=maxj+3))
            c=rng.randrange(q)
            ex=evaluate(C[j],x,P)
            ey=evaluate(C[j],y,P)
            check(evaluate(C[j],P.add(x,y),P)==P.add(ex,ey))
            check(evaluate(C[j],P.mul((c,),x),P)==P.mul((c,),ex))
            check(P.red(ex,D[j])==(x[j] if j<len(x) else 0))
    # For q^h classes the residue evaluation matrix of digit products
    # must be invertible. Directly evaluate the normalized E_j.
    for h in range(1,3):
        M=q**h
        rows=[]
        for a in range(M):
            z=trim(digits(a,q,h))
            es=[P.red(evaluate(C[j],z,P),D[j]) for j in range(h)]
            row=[]
            for n in range(M):
                v=1
                for e,k in zip(es,digits(n,q,h)):v=f.mul(v,f.pow(e,k))
                row.append(v)
            rows.append(row)
        check(rank(rows,f)==M)
    # Normalized restriction E_j(x_a+t^h Z): exact sparse coefficients
    # from additivity, computed in F_q[t], divided by D_j with weight.
    for h in range(0,3):
        M=q**h
        reduced=[]
        for a in range(M):
            x=trim(digits(a,q,h))
            redj=[]
            for j in range(maxj+1):
                Q={i:P.shift(c,h*i) for i,c in C[j].items()}
                Q[0]=evaluate(C[j],x,P)
                m=W(q**(j-h),q) if j>=h else 0
                red={i:P.red(c,D[j],m) for i,c in Q.items()}
                red={i:c for i,c in red.items() if c}
                if j<h:
                    expected=x[j] if j<len(x) else 0
                    check(red==({0:expected} if expected else {}))
                else:check(max(red)==q**(j-h))
                redj.append(red)
            reduced.append(redj)
        # Leading-degree matrices for G_{h,n}, using exact polynomial
        # products of the computed integral reductions.
        for d in range(min(q, q**(maxj+1-h))):
            matrix=[]
            for a in range(M):
                row=[]
                for rr in range(M):
                    n=M*d+rr; ds=digits(n,q,maxj+1)
                    check(W(n//M,q)==sum(ds[j]*W(q**(j-h),q)
                                         for j in range(h,maxj+1)))
                    out={0:(1,)}
                    for j,k in enumerate(ds):
                        g={i:(c,) for i,c in reduced[a][j].items()}
                        out=sparse_mul(out,sparse_pow(g,k,P),P)
                    check(not out or max(out)<=d)
                    row.append(out.get(d,(0,))[0])
                matrix.append(row)
            check(rank(matrix,f)==M)
    # Exact triangular evaluation identities behind the coefficient recursion.
    for j in range(maxj+1):
        for k in range(j,maxj+1):
            val=evaluate(C[k],Tpow(j),P)
            check(val==D[k] if j==k else not val)
    # Weighted coordinate norm for purely inseparable L/K model:
    # reindex exponents under t=pi^p, so the first nonzero pi exponent
    # is the minimum over disjoint congruence classes.
    p=2 if q==4 else q
    for _ in range(120):
        coords=[]
        for i in range(p):
            lo=rng.randint(-5,5)
            coeffs={k:rng.randrange(q) for k in range(lo,lo+7)}
            coords.append({k:c for k,c in coeffs.items() if c})
        expanded={}
        for i,c in enumerate(coords):
            for k,v in c.items():
                exponent=p*k+i
                check(exponent not in expanded)
                expanded[exponent]=v
        minima=[p*min(c)+i for i,c in enumerate(coords) if c]
        check(min(expanded,default=float("inf"))==min(minima,default=float("inf")))
print(f"{checks} exact checks PASS")
