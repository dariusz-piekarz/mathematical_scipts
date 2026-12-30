"""Finite exact norm/trace checks in the model X^n-p (separable char 0)."""
from fractions import Fraction as F
from random import Random
rng=Random(25)
checks=0
def vp(x,p):
    x=F(x)
    if not x:return float('inf')
    def order(n):
        n=abs(n);j=0
        while n%p==0:n//=p;j+=1
        return j
    return order(x.numerator)-order(x.denominator)
def det(a):
    a=[list(map(F,row)) for row in a];v=F(1)
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return F(0)
        if i!=k:a[i],a[k]=a[k],a[i];v=-v
        b=a[i][i];v*=b
        for j in range(i+1,len(a)):
            c=a[j][i]/b
            for k in range(i+1,len(a)):a[j][k]-=c*a[i][k]
            a[j][i]=0
    return v
def matrix(c,p,e):
    a=[[F(0)]*e for _ in range(e)]
    for j in range(e):
        for i,x in enumerate(c):
            z,k=divmod(i+j,e)
            a[k][j]+=x*F(p)**z
    return a
def shifted(c,p,e,r):
    a=[F(0)]*e
    for i,x in enumerate(c):
        z,k=divmod(i+r,e)
        a[k]+=x*F(p)**z
    return a
for p in (2,3,5,7):
    for e in range(1,8):
        d=e*vp(e,p)+e-1
        for r in range(-e,3*e+3):
            values=[]
            for j in range(e):
                c=[0]*e;c[j]=1
                a=matrix(shifted(c,p,e,r),p,e)
                values.append(vp(sum(a[i][i] for i in range(e)),p))
            assert min(values)==(r+d)//e;checks+=1
        for r in range(1,2*e+4):
            for _ in range(12):
                c=[rng.randrange(-5,6) for i in range(e)]
                x=shifted(c,p,e,r)
                a=matrix(x,p,e)
                tr=sum(a[i][i] for i in range(e))
                oneplus=x.copy();oneplus[0]+=1
                norm=det(matrix(oneplus,p,e))
                assert vp(norm-1-tr,p)>=(2*r+e-1)//e;checks+=1
                assert vp(tr,p)>=(r+d)//e;checks+=1
                if r>d:
                    assert vp(norm-1,p)>=(r+d)//e;checks+=1
                if any(x):
                    assert vp(det(a),p)==min(e*vp(v,p)+i for i,v in enumerate(x));checks+=1
print(f'{checks} exact norm and trace checks PASS')
