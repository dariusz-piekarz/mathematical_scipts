"""Finite models for ME-12: zero strips and product associativity."""
from math import inf
from itertools import product
import unittest

def mul(a,b):
    return 0 if a==0 or b==0 else a*b

class Chapter12Audit(unittest.TestCase):
    def test_associative_extended_masses(self):
        for a,b,c in product((0,1,2,inf),repeat=3):
            self.assertEqual(mul(mul(a,b),c),mul(a,mul(b,c)))

    def test_null_strips(self):
        for a,b,c,d in product((0,1,inf),repeat=4):
            w=(a,0,b);v=(c,0,d)
            mass=lambda S: sum(mul(w[i],v[j]) for i,j in S)
            strip={(i,j) for i in range(3) for j in range(3) if i==1 or j==1}
            self.assertEqual(mass(strip),0)
            for i,j in product(range(3),repeat=2):
                e={(i,j)}
                self.assertEqual(mass(e),mass(e.symmetric_difference(strip)))
