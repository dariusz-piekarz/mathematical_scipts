"""Finite models for ME-14: generalized Hölder and representative approximation."""
from fractions import Fraction
from itertools import product
import unittest

class Chapter14Audit(unittest.TestCase):
    def test_complex_simple_approximation_bound(self):
        for a,b,n in product(range(-8,9),range(-8,9),range(1,5)):
            u,v=Fraction(a,8),Fraction(b,8)
            def approx(x):
                return (-1 if x<0 else 1)*Fraction((2**n*min(abs(x),n))//1,2**n)
            x,y=approx(u),approx(v)
            self.assertLessEqual(x*x+y*y,u*u+v*v)
            self.assertTrue(abs(x-u)<Fraction(1,2**n))
            self.assertTrue(abs(y-v)<Fraction(1,2**n))

    def test_holder_endpoints_with_zero_weight(self):
        for a,b,c,d,w,v in product(range(3),repeat=6):
            f=(a,b);g=(c,d);weights=(w,v)
            norm_inf=max((x for x,z in zip(g,weights) if z>0),default=0)
            self.assertLessEqual(sum(x*y*z for x,y,z in zip(f,g,weights)),
                                 norm_inf*sum(x*z for x,z in zip(f,weights)))
