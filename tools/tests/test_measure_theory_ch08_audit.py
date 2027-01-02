"""Finite models for ME-08: signed monotonicity and Fatou lower shifts."""
from itertools import product
from math import inf
import unittest

def mul(a,b):
    return 0 if a == 0 or b == 0 else a*b

def nonnegative(values, weights):
    return sum(mul(a,w) for a,w in zip(values,weights))

class Chapter08Audit(unittest.TestCase):
    def test_signed_monotonicity(self):
        for a,b,c,d,w,v in product((-1,0,1), repeat=6):
            if w<0 or v<0 or a>c or b>d:
                continue
            f, g, weights = (a,b), (c,d), (w,v)
            self.assertLessEqual(sum(x*m for x,m in zip(f,weights)),
                                 sum(x*m for x,m in zip(g,weights)))

    def test_integrable_lower_shift(self):
        for a,b,c,d,w,v in product((-1,0,1,inf),(-1,0,1,inf),(1,2),(1,2),(0,1,2),(0,1,2)):
            f,g,weights=(a,b),(c,d),(w,v)
            fp=tuple(max(x,0) for x in f)
            fm=tuple(max(-x,0) for x in f)
            h=tuple(x+y for x,y in zip(f,g))
            self.assertEqual(nonnegative(h,weights)+nonnegative(fm,weights),
                             nonnegative(fp,weights)+nonnegative(g,weights))
            self.assertEqual(nonnegative(h,weights),
                             nonnegative(fp,weights)-nonnegative(fm,weights)+nonnegative(g,weights))
