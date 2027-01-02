"""Finite models for ME-07: extended nonnegative and signed integrals."""
from itertools import product
from math import inf
import unittest

def mul(a,b):
    return 0 if a == 0 or b == 0 else a*b

def integral(s, weights):
    return sum(mul(a,w) for a,w in zip(s,weights))

class Chapter07Audit(unittest.TestCase):
    def test_scaling_with_infinite_atoms(self):
        for f,g,c,w,v in product((0,1,2), (0,1,2),(0,1,2),(0,1,inf),(0,1,inf)):
            self.assertEqual(integral([c*f,c*g],[w,v]),mul(c,integral([f,g],[w,v])))

    def test_positive_negative_parts(self):
        for a,b,w,v in product((-inf,-2,0,2,inf),(-inf,-2,0,2,inf),(0,1,inf),(0,1,inf)):
            f=(a,b); weights=(w,v)
            pos=integral([max(x,0) for x in f],weights)
            neg=integral([max(-x,0) for x in f],weights)
            absolute=integral(list(map(abs,f)),weights)
            self.assertEqual(absolute,pos+neg)
            if absolute < inf:
                self.assertLessEqual(abs(pos-neg),absolute)

    def test_restriction_and_null_modification(self):
        for a,b,c,w,v in product((0,1,inf),(0,1,inf),(0,1,inf),(0,1,inf),(0,1,inf)):
            self.assertEqual(integral([a,0],[w,v]),integral([a],[w]))
            self.assertEqual(integral([a,b],[w,0]),integral([a,c],[w,0]))
            dm=integral([a,b],[w,v])
            for t in (1,2):
                count=sum(q for x,q in zip((a,b),(w,v)) if x>=t)
                self.assertLessEqual(count,dm/t)
