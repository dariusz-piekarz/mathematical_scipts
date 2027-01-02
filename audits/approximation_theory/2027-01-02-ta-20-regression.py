"""Finite exact verification of defect-dependent rational tangent spaces."""
from fractions import Fraction as F
from math import comb
n=0
def check(b):
    global n
    assert b
    n+=1
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def rank(A):
    A=[list(map(F,row)) for row in A];r=0
    for j in range(len(A[0])):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];q=A[r][j];A[r]=[a/q for a in A[r]]
        for k in range(r+1,len(A)):
            q=A[k][j];A[k]=[x-q*y for x,y in zip(A[k],A[r])]
        r+=1
        if r==len(A):break
    return r
# Coprime p=x^dp, q=(2+x)^dq (valid on [-1,1]).
for m in range(6):
    for k in range(6):
        for dp in range(m+1):
            for dq in range(k+1):
                p=[0]*dp+[1];q=[comb(dq,j)*2**(dq-j) for j in range(dq+1)]
                delta=min(m-dp,k-dq);D=m+k-delta
                columns=[]
                for j in range(m+1):columns.append(([0]*j+q+[0]*(D+1))[:D+1])
                for j in range(k+1):columns.append(([0]*j+[-x for x in p]+[0]*(D+1))[:D+1])
                check(rank(list(zip(*columns)))==D+1)
                # Tangent numerator explicit u=x^m, v=1+x^k.
                u=[0]*m+[1];v=[1]+[0]*max(0,k-1)+[1] if k else [2]
                A=mul(u,q);B=mul(p,v)
                P=[(A[j] if j<len(A) else 0)-(B[j] if j<len(B) else 0) for j in range(max(len(A),len(B)))]
                check(all(z==0 for z in P[D+1:]))
# Barycentric leading-coefficient identity on rational alternating nodes.
for D in range(10):
    x=[F(j*j+j,17) for j in range(D+2)]
    den=[]
    for i,a in enumerate(x):
        z=F(1)
        for j,b in enumerate(x):
            if i!=j:z*=a-b
        den.append(z)
    for k in range(D+1):check(sum(a**k/z for a,z in zip(x,den))==0)
    check(sum(a**(D+1)/z for a,z in zip(x,den))==1)
# Defect example x² minus 1/2.
check([F(x*x)-F(1,2) for x in [-1,0,1]]==[F(1,2),F(-1,2),F(1,2)])
print(f"TA-20: {n} exact assertions PASS")
