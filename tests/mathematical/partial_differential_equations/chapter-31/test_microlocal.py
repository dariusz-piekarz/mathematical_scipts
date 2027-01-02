"""Finite regressions of formulas and cutoffs, not substitutes for proofs."""
import math
import unittest

class Microlocal(unittest.TestCase):
    def test_composition_differential(self):
        for x in (-2,0,3):
            for xi in (1,2,-4):
                # D_x composed with multiplication by b(x)=x²
                a=xi; b=x*x
                symbol=a*b+(1/1j)*2*x
                self.assertEqual(symbol,xi*x*x-2j*x)
    def test_adjoint(self):
        # formal adjoint of bD is Db
        for x in (-2,0,3):
            for xi in (1,2):
                self.assertEqual(x*x*xi+2*x/1j,x*x*xi-2j*x)
    def test_diffeomorphism_covector(self):
        for c in (-3,.5,2):
            # coordinate r=x-ct, s=x+ct
            for xi in (-2,1):
                tau=-c*xi
                self.assertAlmostEqual(tau+c*xi,0)
    def test_eikonal(self):
        for c in (.5,1,3):
            for xi in (1,2,7):
                tau=c*xi
                self.assertAlmostEqual(-tau*tau+c*c*xi*xi,0)
    def test_cone_separation(self):
        for xi in (1,10,100):
            for zeta in (-1,-5,-100):
                self.assertEqual(abs(xi-zeta),abs(xi)+abs(zeta))
    def test_point_threshold(self):
        for d in (1,2,3):
            self.assertLess(2*(-d/2-.1)+d-1,-1)
            self.assertEqual(2*(-d/2)+d-1,-1)
    def test_parametrix_terms(self):
        # p=x*xi, q0=(x*xi)^-1 locally; correction cancels order -1 symbol.
        for x in (1,2,4):
            for xi in (2,3,7):
                p=x*xi
                q0=1/p
                r1=(-1/(x*xi**2))*xi/1j
                q1=-r1/p
                self.assertAlmostEqual(abs(q1*p+r1),0)
                self.assertAlmostEqual(p*q0,1)
    def test_nonstationary_linear(self):
        for c in (-2,1,3):
            for xi in (-1,2):
                zeta=xi/c
                self.assertAlmostEqual(c*zeta-xi,0)
if __name__=='__main__': unittest.main()
