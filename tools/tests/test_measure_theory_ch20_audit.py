"""Finite models for compact approximation and positive reweighting."""
import itertools
from fractions import Fraction
import unittest


class TestME20Audit(unittest.TestCase):
    def test_weight_dyadic_approximations_and_band_error(self):
        for weights in itertools.product([Fraction(0),Fraction(1,7),Fraction(1,2),Fraction(3),Fraction(17,4)],repeat=3):
            mass=[Fraction(1,6),Fraction(1,3),Fraction(1,2)]
            total=sum(a*b for a,b in zip(weights,mass))
            for n in range(1,8):
                dyadic=2**n
                approximated=[Fraction(sum(k < w*dyadic for k in range(1,n*dyadic+1)),dyadic) for w in weights]
                self.assertLessEqual(sum(a*b for a,b in zip(approximated,mass)),total)
                if n>max(weights):
                    self.assertLessEqual(total-sum(a*b for a,b in zip(approximated,mass)),Fraction(1,dyadic))

    def test_finite_gaussian_covariance_trace(self):
        for n in range(1,25):
            trace=sum(Fraction(1,4**i) for i in range(1,n+1))
            self.assertEqual(trace,(1-Fraction(1,4**n))/3)
        for h in itertools.product(range(-2,3),repeat=4):
            var=sum(Fraction(x*x,4**i) for i,x in enumerate(h,1))
            self.assertLessEqual(var,Fraction(sum(x*x for x in h),4))
