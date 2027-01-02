"""Finite exact checks supplementary to RC-26."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
# Exact scalar Taylor remainder on cubic maps.
for u,h,a,b in product(range(-4,5),range(-3,4),range(-2,3),range(-2,3)):
 F=lambda x:a*x*x+b*x*x*x
 D=2*a*u+3*b*u*u
 r=F(u+h)-F(u)-D*h
 check(r==(a+3*b*u)*h*h+b*h*h*h)
 R=max(abs(u),abs(u+h))
 L=2*abs(a)+6*abs(b)*R
 check(abs(r)<=Q(L,2)*h*h)
# Parameter recovery a,b from two moments and error transfer.
for a,b in product(range(-6,7),repeat=2):
 y1=a+Q(b,2);y2=Q(a,2)+Q(b,3)
 check(4*y1-6*y2==a and -6*y1+12*y2==b)
 for e1,e2 in product((Q(i,3) for i in range(-3,4)),repeat=2):
  da=4*e1-6*e2;db=-6*e1+12*e2
  check(abs(da)<=10 and abs(db)<=18 and abs(da)+abs(db)<=28)
# Local conditional stability of the quadratic positive scalar model.
for u,v in product((Q(i,8) for i in range(4,13)),repeat=2):
 check(abs(u*u-v*v)>=abs(u-v))
print(f'RC-26: {n} exact checks PASS')
