"""Exact check of the conformal Reeb field for a positive polynomial."""
from fractions import Fraction as F
from random import Random
rng=Random(1801)
for _ in range(500):
    x,y,z=[F(rng.randint(-20,20),rng.randint(1,9)) for _ in range(3)]
    f=1+x*x+y*y+z*z
    fx,fy,fz=2*x,2*y,2*z
    R=(fy/f**2,-(fx+y*fz)/f**2,1/f+y*fy/f**2)
    def alpha(v):return v[2]-y*v[0]
    def df(v):return fx*v[0]+fy*v[1]+fz*v[2]
    assert f*alpha(R)==1
    for v in ((1,0,0),(0,1,0),(0,0,1)):
        assert df(R)*alpha(v)-df(v)*alpha(R)+f*(R[0]*v[1]-R[1]*v[0])==0
    assert (R[0]==R[1]==0)==(fy==0 and fx+y*fz==0)
print("TWZ18 500 exact rescaled Reeb field groups PASS")
