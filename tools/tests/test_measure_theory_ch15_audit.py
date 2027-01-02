"""Finite models for ME-15: canonical bilinear pairings and equivalent weights."""
from fractions import Fraction
from itertools import product
import unittest

class Chapter15Audit(unittest.TestCase):
    def test_canonical_pairing(self):
        for a,b,c,d in product(range(-3,4),repeat=4):
            z=complex(a,b); w=complex(c,d)
            self.assertEqual((1j*z)*w,1j*(z*w))
            self.assertEqual((z.conjugate()).conjugate(),z)

    def test_weighted_measure_change(self):
        for w0,w1,f,g in product(range(1,5),range(1,5),range(-2,3),range(-2,3)):
            weights=(Fraction(1,w0),Fraction(1,2*w1));vals=(f,g)
            h=[Fraction(x,w) for x,w in zip(vals,weights)]
            self.assertEqual(sum(abs(a)*w for a,w in zip(h,weights)),
                             sum(abs(x) for x in vals))
