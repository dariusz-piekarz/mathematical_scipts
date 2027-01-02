"""Finite witness checks for minimal gradient calculus."""
import unittest
from itertools import product
class AMM07(unittest.TestCase):
    def test_min_energy(self):
        for p in (1,1.5,2,4):
            g=(2,4,0,1);h=(1,3,2,1);k=tuple(map(min,g,h))
            self.assertLessEqual(sum(t**p for t in k),sum(t**p for t in g))
            self.assertLessEqual(sum(t**p for t in k),sum(t**p for t in h))
    def test_truncation_line(self):
        T=lambda x:max(1,min(2,x))
        for x,y in product((0,.5,1,1.5,2,2.5,3),repeat=2):
            s,t=sorted((x,y)); overlap=max(0,min(t,2)-max(s,1))
            self.assertAlmostEqual(abs(T(y)-T(x)),overlap)
    def test_product_derivative_bound(self):
        for x,a,b in product((-2,-1,0,1,2),(-2,1,3),(-1,2,4)):
            u=a*x+1;v=b*x-2
            self.assertLessEqual(abs(a*v+b*u),abs(a)*abs(v)+abs(b)*abs(u))
if __name__=='__main__':unittest.main()
