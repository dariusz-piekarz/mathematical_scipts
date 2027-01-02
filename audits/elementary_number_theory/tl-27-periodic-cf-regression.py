from math import isqrt,gcd
from functools import lru_cache

checks=0

def check(condition):
    global checks
    assert condition
    checks+=1

def a_floor(D,P,Q,conj=False):
    h=isqrt(D)
    # sqrt(D) lies strictly between h and h+1.
    if not conj:
        return (P+h)//Q if Q>0 else (P+h+1)//Q
    return (P-h-1)//Q if Q>0 else (P-h)//Q

def step(D,P,Q):
    check(Q!=0 and (D-P*P)%Q==0)
    a=a_floor(D,P,Q)
    Pn=a*Q-P
    Qn=(D-Pn*Pn)//Q
    check(Qn!=0 and (D-Pn*Pn)%Qn==0)
    return a,Pn,Qn

def reduced(D,P,Q):
    return a_floor(D,P,Q)>=1 and a_floor(D,P,Q,True)==-1

def orbit(D,P,Q):
    states=[]
    coeffs=[]
    seen={}
    while (P,Q) not in seen:
        seen[P,Q]=len(states)
        states.append((P,Q))
        a,P,Q=step(D,P,Q)
        coeffs.append(a)
        assert len(states)<10000
    return states,coeffs,seen[P,Q]

for D in range(2,301):
    if isqrt(D)**2==D:
        continue
    states,A,i=orbit(D,0,1)
    check(i==1)
    period=A[1:]
    l=len(period)
    check(period[-1]==2*isqrt(D))
    check(period[:-1]==period[-2::-1])
    check(states[l]==(isqrt(D),1))
    check(all(Q!=1 for P,Q in states[1:l]))
    p0,p1,q0,q1=0,1,1,0
    P,Q=0,1
    for j in range(3*l+1):
        a,P,Q=step(D,P,Q)
        p0,p1=p1,a*p1+p0
        q0,q1=q1,a*q1+q0
        check(p1*p1-D*q1*q1==(-1)**(j+1)*Q)
        check(reduced(D,P,Q))
    for P0 in range(-10,11):
        for Q0 in range(-9,10):
            if Q0==0 or (D-P0*P0)%Q0:
                continue
            states,A,i=orbit(D,P0,Q0)
            check(all(reduced(D,P,Q) for P,Q in states[i:]))
            if reduced(D,P0,Q0):
                check(i==0)

check(orbit(2,0,1)[1]==[1,2])
check(orbit(13,0,1)[1]==[3,1,1,1,1,6])
check(orbit(23,0,1)[1]==[4,1,3,1,8])
print(f"TL-27: {checks} exact checks PASS")
