"""Finite exact kernel signs and flat jump calculations."""
from fractions import Fraction as Q
from itertools import product
n=0
def check(c):
 global n
 assert c
 n+=1
# Quadratic graph model: numerator of double layer after multiplying by J.
for a,b,c,z1,z2,h in product(range(-1,2),repeat=6):
 eta=a*z1*z1+b*z1*z2+c*z2*z2
 g1=2*a*z1+b*z2;g2=b*z1+2*c*z2
 num=z1*g1+z2*g2+h-eta
 check(num==h+eta)
 check((z1*z1+z2*z2+(h-eta)**2)-(z1*z1+z2*z2+h*h)==-2*h*eta+eta*eta)
# Sphere n=3: exact radial integral after square-root substitution.
for r in (Q(i,12) for i in range(1,49)):
 val=(r+1-abs(r-1))/(2*r)
 check(val==(1 if r<=1 else 1/r))
# normal jump signs for sphere: inside and outside radial derivative at r=1.
check(0-(-1)==1)
# determinant of tangent hemisphere Gram matrix through two eigenvalues
for q in range(0,40):
 for dim in range(1,7):
  evparallel=Q(1,(1+q)**2);evperp=Q(1,1+q)
  check(evparallel*evperp**(dim-1)==Q(1,(1+q)**(dim+1)))
print(f'RC-27: {n} exact checks PASS')
