"""Finite models for the measure-Cauchy and Scheffé arguments in ME-09."""
from fractions import Fraction
from itertools import product
import unittest

class Chapter09Audit(unittest.TestCase):
    def test_tail_exception_inclusion(self):
        # If all adjacent differences from k onward are at most 2^-k,
        # the endpoints differ by at most the geometric tail.
        for increments in product((-2,-1,0,1,2), repeat=4):
            seq=[Fraction(0)]
            for k, step in enumerate(increments, 1):
                seq.append(seq[-1]+step*Fraction(1,2**k))
            for k in range(1,5):
                if all(abs(seq[l]-seq[l-1])<=Fraction(1,2**l)
                       for l in range(k,5)):
                    self.assertLessEqual(abs(seq[-1]-seq[k-1]), Fraction(1,2**(k-1)))

    def test_variation_bound_for_density_differences(self):
        for f,g,h in product(range(4),repeat=3):
            a=(f,g,h); b=(h,f,g)
            # All bipartitions of a three-point space.
            for bits in product((False,True),repeat=3):
                delta=sum(x-y for x,y,z in zip(a,b,bits) if z)
                complement=sum(x-y for x,y,z in zip(a,b,bits) if not z)
                self.assertLessEqual(abs(delta)+abs(complement),
                                     sum(abs(x-y) for x,y in zip(a,b)))
