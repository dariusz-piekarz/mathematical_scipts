"""Finite exact recurrence and Liouville transform checks plus model comparisons."""
from fractions import Fraction as F
import mpmath as mp
def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(a,b):
    return trim([(a[k] if k<len(a) else F(0))+(b[k] if k<len(b) else F(0)) for k in range(max(len(a),len(b)))])
def sc(a,c):return trim([x*c for x in a])
def der(a):return trim([k*a[k] for k in range(1,len(a))] or [F(0)])
def inte(a):return [F(0)]+[v/(k+1) for k,v in enumerate(a)]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def evalp(a,t):return sum(x*t**k for k,x in enumerate(a))
count=0
for m in [F(i,j) for i in range(-20,21) for j in range(1,10)]:
    # q=x^m, h=x^(-m/4), formula r(x)= -m(m+4)x^(-m-2)/16
    assert m*(m-1)/4-5*m*m/16==-m*(m+4)/16;count+=1
    assert -(-m/4)*(-m/4-1)==-m*(m+4)/16;count+=1
for sig in [-1,1]:
    for c in [F(i,3) for i in range(-5,6)]:
        for d in [F(-2),F(0),F(1,2),F(3)]:
            r=[c,d,F(1,4)];A=[[F(1)]]
            for k in range(1,10):
                a=A[-1]
                nexta=inte(sc(add(mul(r,a),sc(der(der(a)),-1)),F(1,2*sig)))
                A.append(nexta)
                res=add(add(der(der(a)),sc(der(nexta),2*sig)),sc(mul(r,a),-1))
                assert res==[0];count+=1
                assert nexta[0]==0;count+=1
                for t in (F(-1),F(0),F(1,3),F(1),F(2),F(7,3)):
                    assert evalp(res,t)==0;count+=1
# Exact Euler Riccati coefficients for Q=x^-2; P_k=c_k/x.
for sig in [-1,1]:
    c=[F(sig)]
    for k in range(1,22):
        c.append((c[k-1]-sum(c[j]*c[k-j] for j in range(1,k)))/(2*c[0]))
        assert sum(c[j]*c[k-j] for j in range(k+1))-c[k-1]==0;count+=1
    assert c[1]==F(1,2) and c[2]==F(sig,8) and c[3]==0 and c[4]==F(-sig,128);count+=1
mp.mp.dps=75
num=0
# Constant r, construct exact amplitudes with data from the order 2 recurrence.
for sig in [mp.mpf(1),mp.j]:
    for r in [mp.mpf('.25'),mp.mpf(1),mp.mpf('-1.5')]:
        for eps in [mp.mpf('.05'),mp.mpf('.025'),mp.mpf('.0125')]:
            l1=-sig/eps+sig/eps*mp.sqrt(1+r*eps**2/(sig*sig))
            l2=-2*sig/eps-l1
            d=eps*r/(2*sig) # order 2 derivative at the anchor
            c1=(d-l2)/(l1-l2);c2=1-c1
            for t in [mp.mpf('0'),mp.mpf('.25'),mp.mpf('.5'),mp.mpf(1)]:
                exact=c1*mp.exp(l1*t)+c2*mp.exp(l2*t)
                approx=1+eps*r*t/(2*sig)+eps**2*r*r*t*t/(8*sig**2)
                assert abs(exact-approx)/eps**3<5;num+=1
                de=c1*l1*mp.exp(l1*t)+c2*l2*mp.exp(l2*t)
                da=eps*r/(2*sig)+eps**2*r*r*t/(4*sig**2)
                assert eps*abs(de-da)/eps**3<5;num+=1
print(count,'exact assertions;',num,'numerical spot checks PASS')
