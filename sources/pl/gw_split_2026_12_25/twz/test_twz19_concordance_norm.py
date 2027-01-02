"""Finite algebraic models for split group and nonexpansive projection."""
from random import Random
rng=Random(1901)
# Abstract Z^2 × Z/7 with tau first coordinate, pi second coordinate.
# This is a toy normed group; not a model claiming to classify knots.
def add(x,y):return (x[0]+y[0],x[1]+y[1],(x[2]+y[2])%7)
def neg(x):return (-x[0],-x[1],(-x[2])%7)
def norm(x):return abs(x[0])+2*abs(x[1])+min(x[2],(-x[2])%7)
def proj(x):return (x[0],0,0)
for _ in range(1000):
    y,z=[(rng.randint(-30,30),rng.randint(-30,30),rng.randrange(7)) for _ in range(2)]
    py=proj(y); ker=add(y,neg(py))
    assert ker[0]==0 and add(py,ker)==y
    assert add(proj(y),proj(z))==proj(add(y,z))
    assert norm(add(proj(y),neg(proj(z))))<=norm(add(y,neg(z)))
    if y[1]==0:assert py[1]==ker[1]==0
print("TWZ19 1000 abstract splitting and projection checks PASS")
