from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random
count=0
def check(x):
 global count
 assert x
 count+=1
# Exact scaling of weighted homogeneous polynomials; integer common powers.
for p,q in product(range(1,7),repeat=2):
 for x,y in product(range(-4,5),repeat=2):
  for s in (Q(1,2),Q(2),Q(3,2)):
   X=s**q*x;Y=s**p*y
   check(abs(X)**p+abs(Y)**q==s**(p*q)*(abs(x)**p+abs(y)**q))
   check(X**p*Y**q==s**(2*p*q)*x**p*y**q)
# Hessian and determinant invariance under rational orthogonal transformations.
for k,l in product(range(1,11),repeat=2):
 c=Q(k*k-l*l,k*k+l*l);s=Q(2*k*l,k*k+l*l)
 check(c*c+s*s==1)
 for a,b in product(range(1,9),repeat=2):
  h11=a*c*c+b*s*s;h22=a*s*s+b*c*c;h12=(a-b)*c*s
  check(h11*h22-h12*h12==a*b)
# First correction expansion coefficient with exact symbolic polynomial moments.
def gauss(n):
 if n%2:return 0
 return factorial(n)//(2**(n//2)*factorial(n//2))
for a,b,c,d in product(range(-2,3),repeat=4):
 # a(h u) = a + b h u + c h^2 u^2, exp(h d u^3 + h^2 c u^4).
 exact=(c*gauss(2)+b*d*gauss(4)+a*(c*gauss(4)+Q(d*d,2)*gauss(6)))
 # multiply formal coefficients h^0,h^1,h^2 with u degree.
 amap={(0,0):a,(1,1):b,(2,2):c}
 emap={(0,0):1,(1,3):d,(2,4):c,(2,6):Q(d*d,2)}
 check(exact==sum(v*w*gauss(i+j) for (h,i),v in amap.items() for (k,j),w in emap.items() if h+k==2))
 check(sum(v*w*gauss(i+j) for (h,i),v in amap.items() for (k,j),w in emap.items() if h+k==1)==0)
# Explicit coefficient after quartic perturbation and normalized moments.
for gamma in [Q(i,j) for i,j in product(range(0,21),range(1,11))]:
 check(gauss(2)-gamma*gauss(4)==1-3*gamma)
# Taylor-integral differentiation weights: polynomial integral of (1-s) s^j.
for j in range(100):
 check(Q(1,j+1)-Q(1,j+2)==Q(1,(j+1)*(j+2)))
print(f'ASY-08: {count} exact assertions PASS')
