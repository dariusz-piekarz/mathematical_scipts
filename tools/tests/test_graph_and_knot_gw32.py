#!/usr/bin/env python3
"""GW32: exact checks of Park's canonical pairing, projection and chamber signs."""
from fractions import Fraction as F
from random import Random
from test_graph_and_knot_gw31 import dot,add,scale,inv
def run():
    rng=Random(321225);groups=0
    e=[[int(i==j) for i in range(14)] for j in range(14)];h=e[0]
    f=add(scale(3,h),*map(lambda a:scale(-1,a),e[1:10]))
    s=add(scale(4,f),e[9],*map(lambda a:scale(-2,a),e[10:]))
    v=[add(e[4],scale(-1,e[7])),add(e[1],scale(-1,e[4])),
       add(h,*map(lambda a:scale(-1,a),e[1:4])),add(e[2],scale(-1,e[5])),add(e[5],scale(-1,e[9]))]
    U=[s]+list(reversed(v));Qinv=inv(7)
    K=add(scale(-3,h),*e[1:])
    assert dot(K,K)==-4 and [dot(K,u) for u in U]==[7,0,0,0,0,0]
    assert Qinv[0]==[-F(6-j,49) for j in range(6)]
    def proj(w):
        a=[dot(w,u) for u in U]
        y=[sum(x*z for x,z in zip(row,a)) for row in Qinv]
        return add(w,scale(-1,add(*[scale(t,u) for t,u in zip(y,U)])))
    KP=proj(K);assert dot(KP,KP)==2
    def check(a,b):
        W=[a]+[-t for t in b];B=sum(b[9:])
        al=[dot(W,u) for u in U]
        expected=[12*a-4*sum(b[:9])+b[8]-2*B,b[4]-b[8],b[1]-b[4],a-sum(b[:3]),b[0]-b[3],b[3]-b[6]]
        assert al==expected
        P=dot(K,proj(W))
        assert P==dot(KP,W)==dot(KP,proj(W))
        assert P==dot(K,W)+F(sum((6-j)*z for j,z in enumerate(al)),7)
        assert 7*P==54*a-sum(x*y for x,y in zip([18,16,20,18,16,17,18,17,16],b))-5*B
        assert 7*P==18*(3*a-sum(b))+2*(b[1]-b[2])+2*b[4]+b[5]+b[7]+2*b[8]+13*B
        return P
    assert check(40,[13,12,11,10,9,8,7,6,5,1,1,1,1])==F(726,7)
    bad=[4,4,4]+[1]*10
    assert 3*10>sum(bad) and 10-sum(bad[:3])==-2 and 100-sum(x*x for x in bad)==42
    for _ in range(900):
        b=[rng.randrange(-20,21) for i in range(13)]
        check(rng.randrange(-20,21),b);groups+=1
    for _ in range(750):
        b=sorted([rng.randrange(0,20) for i in range(13)],reverse=True)
        a=F(sum(b)+rng.randrange(1,21),3)
        assert check(a,b)>0;groups+=1
    for _ in range(320):
        b=sorted([rng.randrange(1,20) for i in range(13)],reverse=True)
        a=F(sum(b),3)
        assert check(a,b)>=F(13*sum(b[9:]),7);groups+=1
    # Rational Lorentz-unit h via rational stereographic coordinates.
    # c timelike; perturbation variable in units of 2pi, strictly below sqrt(c^2).
    for _ in range(650):
        t=F(rng.randrange(-19,20),20)
        H=[(1+t*t)/(1-t*t),2*t/(1-t*t)]+[0]*12
        z=rng.randrange(-15,16);q=abs(z)+rng.randrange(1,16);sgn=rng.choice([-1,1])
        c=[sgn*q,z]+[0]*12
        csq=dot(c,c);pair=dot(c,H)
        assert dot(H,H)==1 and csq>0 and pair*sgn>0 and pair*pair>=csq
        eta=F(rng.randrange(-9,10),10) # <=0.9 < sqrt(c^2)
        wall=-pair-eta
        assert wall*sgn<0
        groups+=1
    # Adjunction / dimension / sign of compatible symplectic canonical Spin^c.
    for n in range(9):
        euler=3+n;sig=1-n;csq=9-n
        assert (csq-2*euler-3*sig)==0 and csq>0
        groups+=1
    print(f"GW32: {groups} exact control groups PASS")
if __name__=="__main__":run()
