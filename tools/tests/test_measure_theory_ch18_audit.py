"""Finite models for RN Hilbert proof and conditional expectations."""
from fractions import Fraction
import itertools
import unittest


class TestME18Audit(unittest.TestCase):
    def test_hilbert_density_ratio_with_null_atoms(self):
        for mu in itertools.product(range(4), repeat=3):
            for nu in itertools.product(range(4), repeat=3):
                if any(m==0 and v!=0 for m,v in zip(mu,nu)):
                    continue
                lam=[m+v for m,v in zip(mu,nu)]
                h=[Fraction(v,l) if l else Fraction(0) for v,l in zip(nu,lam)]
                f=[v/(1-v) if v<1 else Fraction(0) for v in h]
                for i,(m,v,l) in enumerate(zip(mu,nu,lam)):
                    self.assertLess(h[i],1)
                    self.assertEqual(h[i]*l,v)
                    self.assertEqual((1-h[i])*l,m)
                    self.assertEqual(f[i]*m,v)

    def test_real_conditional_expectation_integrals_and_projection(self):
        for weights in itertools.product(range(3), repeat=3):
            if sum(weights)==0:
                continue
            P=[Fraction(w,sum(weights)) for w in weights]
            for Y in itertools.product(range(-2,3), repeat=3):
                groups=((0,1),(2,))
                Z=[Fraction(0)]*3
                for group in groups:
                    mass=sum(P[i] for i in group)
                    mean=sum(P[i]*Y[i] for i in group)/mass if mass else Fraction(0)
                    for i in group:
                        Z[i]=mean
                    self.assertEqual(sum(P[i]*Z[i] for i in group),
                                     sum(P[i]*Y[i] for i in group))
                self.assertLessEqual(sum(P[i]*abs(Z[i]) for i in range(3)),
                                     sum(P[i]*abs(Y[i]) for i in range(3)))
                self.assertLessEqual(sum(P[i]*Z[i]**2 for i in range(3)),
                                     sum(P[i]*Y[i]**2 for i in range(3)))
                self.assertEqual(sum(P[i]*(Y[i]-Z[i])*Z[i] for i in range(3)),0)
