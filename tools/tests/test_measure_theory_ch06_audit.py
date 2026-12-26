"""Finite models for chapter ME-06: threshold sets and simple approximation."""
from fractions import Fraction
from itertools import product
from math import floor, inf
import unittest

class Chapter06Audit(unittest.TestCase):
    def test_extended_operations(self):
        vals = [-inf, -2, -1, 0, 1, 2, inf]
        for f, g, a in product(vals, vals, range(-3,4)):
            self.assertEqual(max(f,g)>a, f>a or g>a)
            self.assertEqual(min(f,g)>a, f>a and g>a)
            self.assertEqual(-f>a, f < -a)
            self.assertEqual(abs(f)>a, a<0 or f>a or f<-a)
            if (f,g) in [(inf,-inf),(-inf,inf)]:
                continue
            d0 = abs(f)<inf and abs(g)<inf
            dp = (f==inf and g>-inf) or (g==inf and f>-inf)
            dm = (f==-inf and g<inf) or (g==-inf and f<inf)
            self.assertEqual(sum((d0,dp,dm)),1)
            self.assertEqual(dp, f+g==inf)
            self.assertEqual(dm, f+g==-inf)

    def test_nonnegative_sum(self):
        vals = [Fraction(i,4) for i in range(13)] + [inf]
        q = [Fraction(i,8) for i in range(-64,65)]
        for f,g,a in product(vals, vals, range(-2,6)):
            self.assertEqual(f+g>a, any(f>v and g>a-v for v in q))

    def test_dyadic_approximants(self):
        for f,n in product([Fraction(i,64) for i in range(385)]+[inf],range(1,9)):
            s = Fraction(floor(2**n*min(f,n)),2**n)
            t = Fraction(floor(2**(n+1)*min(f,n+1)),2**(n+1))
            self.assertTrue(0<=s<=t<=f)
            if f<n:
                self.assertTrue(0<=f-s<Fraction(1,2**n))
            if f==inf:
                self.assertEqual(s,n)

    def test_signed_quantization(self):
        for f,n in product([Fraction(i,64) for i in range(-128,129)],range(1,8)):
            s = Fraction(floor(2**n*f),2**n)
            self.assertTrue(0<=f-s<Fraction(1,2**n))

    def test_typewriter(self):
        for n in range(1,257):
            k = n.bit_length()-1
            j = n-2**k
            self.assertTrue(0<=j<2**k)
        for k in range(1,8):
            for x in (Fraction(i,128) for i in range(128)):
                j = floor(x*2**k)
                self.assertTrue(Fraction(j,2**k)<=x<Fraction(j+1,2**k))
                self.assertEqual(sum(Fraction(l,2**k)<=x<Fraction(l+1,2**k) for l in range(2**k)),1)
