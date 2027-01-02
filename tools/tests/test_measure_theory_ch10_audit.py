"""Finite models for ME-10: approximation budgets and essential-supremum gap."""
from fractions import Fraction
from itertools import product
import unittest

class Chapter10Audit(unittest.TestCase):
    def test_three_error_budget(self):
        for p,a,b,c in product(range(1,5),range(-3,4),range(-3,4),range(-3,4)):
            self.assertLessEqual(abs(a+b+c)**p,3**(p-1)*(abs(a)**p+abs(b)**p+abs(c)**p))

    def test_approximation_by_signed_floor(self):
        for n in range(-64,65):
            value=Fraction(n,16)
            for h in (Fraction(1,2),Fraction(1,4),Fraction(1,8)):
                q=h*(value//h)
                self.assertTrue(0<=value-q<h)
