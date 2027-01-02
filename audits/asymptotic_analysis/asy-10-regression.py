from fractions import Fraction as Q
from math import comb, factorial
from itertools import product
from random import Random
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact Fourier symbol of D_H^r for diagonal rational matrices,
# then multinomial expansion over derivative counts.
for a,b in product([i for i in range(-4,5) if i],repeat=2):
 for x,y in product(range(-4,5),repeat=2):
  for r in range(7):
   v=-Q(x*x,a)-Q(y*y,b)
   check(v**r==sum(comb(r,j)*(-Q(x*x,a))**j*(-Q(y*y,b))**(r-j) for j in range(r+1)))
# Exact inverse for a rotated diagonal Hessian, identity and quadratic form.
for a,b in product([-3,-2,-1,1,2,3],repeat=2):
 for t in range(1,11):
  c=Q(1-t*t,1+t*t);s=Q(2*t,1+t*t)
  H11=a*c*c+b*s*s;H22=a*s*s+b*c*c;H12=(a-b)*s*c
  J11=c*c/a+s*s/b;J22=s*s/a+c*c/b;J12=(Q(1,a)-Q(1,b))*s*c
  check(H11*J11+H12*J12==1)
  check(H12*J12+H22*J22==1)
  check(H11*J12+H12*J22==0)
  check(H11*H22-H12*H12==a*b)
  for x,y in product(range(-2,3),repeat=2):
   check(J11*x*x+2*J12*x*y+J22*y*y==Q(1,a)*(c*x+s*y)**2+Q(1,b)*(-s*x+c*y)**2)
# Damping inverse real part and limit denominator (exact rational complex components).
for eps,l,h in product(range(1,10),range(1,10),[-3,-2,-1,1,2,3]):
 D=eps*eps+(l*h)**2
 re=Q(eps,D);im=Q(l*h,D)
 check(re>0)
 check(eps*re+l*h*im==1)
 check(eps*im-l*h*re==0)
 check(D>=(l*h)**2)
# Exact parity and model moments (symbolic root of unity tracking by exponent).
for k in range(3,60):
 for sig in (-1,1):
  neg=sig*(-1)**k
  check((sig==neg)==(k%2==0))
  check((sig+neg==0)==(k%2==1))
 # h=1/n and lambda=n^k: remainder scale lambda^-1 h^(2-k)=h^2.
 for n in range(2,30):
  h=Q(1,n);lam=Q(n**k)
  check(h**(2-k)/lam==h*h)
  check((h**(2-k)-1)/(k-2)==(1-h**(2-k))/(2-k))
# Sylvester determinant factor for rational nonsingular transforms.
for a,b,c,d in product(range(-2,3),repeat=4):
 det=a*d-b*c
 if det==0:continue
 for sign1,sign2 in product((-1,1),repeat=2):
  k11=sign1*a*a+sign2*c*c
  k12=sign1*a*b+sign2*c*d
  k22=sign1*b*b+sign2*d*d
  check(k11*k22-k12*k12==det*det*sign1*sign2)
print(f'ASY-10: {count} exact assertions PASS')
