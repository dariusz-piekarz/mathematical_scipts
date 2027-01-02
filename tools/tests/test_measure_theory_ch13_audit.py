"""Finite models for ME-13: dyadic domains and bounded density quadrature."""
from fractions import Fraction
from itertools import product
import unittest

class Chapter13Audit(unittest.TestCase):
    def test_dyadic_nesting(self):
        intervals=[(Fraction(k,2**n),Fraction(k+1,2**n))
                   for n in range(5) for k in range(-2**n,2**n)]
        for a,b in intervals:
            for c,d in intervals:
                self.assertTrue(b<=c or d<=a or (a<=c and d<=b) or (c<=a and b<=d))

    def test_quadrature_modulus(self):
        for n in range(1,65):
            # J(x)=1+x, midpoint quadrature is exact, with Lipschitz bound as in proof.
            total=sum((1+Fraction(2*j+1,2*n))*Fraction(1,n) for j in range(n))
            self.assertEqual(total,Fraction(3,2))
            left=sum((1+Fraction(j,n))*Fraction(1,n) for j in range(n))
            self.assertLessEqual(abs(left-total),Fraction(1,n))
