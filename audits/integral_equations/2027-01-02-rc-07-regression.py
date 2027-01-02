"""Finite exact checks supplementary to RC-07."""
from fractions import Fraction as Q
from itertools import product
from math import factorial,comb
n=0
def check(c):
    global n
    assert c
    n+=1
# Integrate monomials t^i s^j against u=s^k; derivative identity.
for i,j,k in product(range(7),repeat=3):
    N=i+j+k+1
    for t in (Q(x,4) for x in range(9)):
        lhs=Q(N,j+k+1)*t**(N-1)
        rhs=t**(i+j+k)+(Q(i,j+k+1)*t**(N-1) if i else 0)
        check(lhs==rhs)
# Higher-order diagonal kernel (t-s)^(m-1) against s^k.
for m,k in product(range(1,9),range(8)):
    coefficient=sum(Q((-1)**j*comb(m-1,j),j+k+1) for j in range(m))
    check(coefficient==Q(factorial(k)*factorial(m-1),factorial(k+m)))
    check(coefficient*Q(factorial(k+m),factorial(k))==factorial(m-1))
# Variable Abel factor: independently compute normalized beta products
# for two compositions, using B(x+1,y)=x/(x+y) B(x,y).
from math import prod
for alpha in (Q(i,16) for i in range(1,16)):
    for k in range(9):
        beta_k_1=Q(1)/(1-alpha)*prod(Q(i)/(i+1-alpha) for i in range(1,k+1))
        beta_k_2=Q(1)/(2-alpha)*prod(Q(i)/(i+2-alpha) for i in range(1,k+1))
        outer_1=prod((1-alpha+i)/Q(1+i) for i in range(k+1))
        outer_2=prod((1-alpha+i)/Q(1+i) for i in range(k+2))
        c1,c2=beta_k_1*outer_1,beta_k_2*outer_2
        check(c1==Q(1,k+1))
        check(c2==(1-alpha)/Q((k+1)*(k+2)))
        for t in (Q(i,8) for i in range(9)):
            composed=c1*t**(k+1)+c2*t**(k+2)
            direct=t**(k+1)/Q(k+1)+(1-alpha)*(t*t**(k+1)/Q(k+1)-t**(k+2)/Q(k+2))
            check(composed==direct)
            check((k+1)*c1*t**k+(k+2)*c2*t**(k+1)==t**k+(1-alpha)*t**(k+1)/Q(k+1))
print(f'RC-07: {n} exact checks PASS')
