"""Finite models for threshold reconstruction and moment indeterminacy."""
import itertools
from fractions import Fraction
import math
import unittest


class TestME21Audit(unittest.TestCase):
    def test_threshold_brackets_and_functional_recovery(self):
        for weights in itertools.product(range(3), repeat=3):
            for f in itertools.product([Fraction(0),Fraction(1,5),Fraction(1,2),Fraction(1)],repeat=3):
                M=max(f)
                if M==0:
                    continue
                actual=sum(w*x for w,x in zip(weights,f))
                for n in (1,2,3,7):
                    step=M/n
                    lo=step*sum(sum(w for w,x in zip(weights,f) if x>i*step) for i in range(1,n+1))
                    hi=step*sum(sum(w for w,x in zip(weights,f) if x>i*step) for i in range(n))
                    self.assertLessEqual(lo,actual)
                    self.assertGreaterEqual(hi,actual)
                    self.assertLessEqual(hi-lo,step*sum(weights))

    def test_lognormal_perturbation_symmetry_after_shift(self):
        for k in range(8):
            for j in range(1,201):
                z=j/37
                base=math.exp(-z*z/2)
                one=base*math.sin(2*math.pi*(z+k))
                two=base*math.sin(2*math.pi*(-z+k))
                self.assertAlmostEqual(one+two,0,places=12)
        # Different perturbations are distinct on a positive open interval.
        for j in range(1,20):
            y=j/100
            self.assertGreater(math.sin(2*math.pi*y),0)
