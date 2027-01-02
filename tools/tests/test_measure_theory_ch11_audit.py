"""Finite models for ME-11: uniform majorants and complex real-axis bounds."""
from fractions import Fraction
from itertools import product
import unittest

class Chapter11Audit(unittest.TestCase):
    def test_uniform_integrability_from_reference_slice(self):
        for f0,d,e,w,v in product(range(3),repeat=5):
            f=(f0+d,-f0+d)
            fn=(f[0]+e,f[1]-e)
            ref=(f0,-f0)
            weights=(w,v)
            self.assertLessEqual(sum(abs(a)*m for a,m in zip(f,weights)),
                                 sum(abs(a)*m for a,m in zip(ref,weights))+d*(w+v))
            self.assertLessEqual(abs(sum((a-b)*m for a,b,m in zip(fn,f,weights))),
                                 e*(w+v))

    def test_complex_line_increment(self):
        for a,b,t in product(range(-4,5),range(-4,5),range(-4,5)):
            z=complex(a,b)
            self.assertAlmostEqual(abs(t*z),abs(t)*abs(z))
