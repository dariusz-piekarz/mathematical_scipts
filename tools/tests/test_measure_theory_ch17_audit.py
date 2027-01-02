"""Finite models for Lebesgue decomposition independent of RN and Cantor digits."""
import itertools
from fractions import Fraction
import unittest


class TestME17Audit(unittest.TestCase):
    def test_hahn_thresholds_and_restriction_decomposition(self):
        for mu in itertools.product(range(3), repeat=3):
            for nu in itertools.product(range(3), repeat=3):
                # For k >= 2 the positive part can be chosen exactly on
                # atoms of zero mu-mass, with zero signed atoms immaterial.
                S = {i for i in range(3) if mu[i] == 0}
                for k in range(2, 5):
                    p = {i for i in range(3) if nu[i] - (2**k)*mu[i] >= 0}
                    self.assertEqual(p,S)
                for mask in range(8):
                    E = {i for i in range(3) if mask & (1 << i)}
                    ac = sum(nu[i] for i in E-S)
                    singular = sum(nu[i] for i in E&S)
                    self.assertEqual(ac+singular, sum(nu[i] for i in E))
                    if sum(mu[i] for i in E) == 0:
                        self.assertEqual(ac,0)
                    if E.isdisjoint(S):
                        self.assertEqual(singular,0)

    def test_cantor_prefix_preimages_and_selfsimilarity(self):
        for n in range(1,9):
            N=2**n
            for k in range(N):
                x = Fraction(2*k+1, 2*N)
                digits = [int(x*2**j)-2*int(x*2**(j-1)) for j in range(1,n+1)]
                self.assertEqual(sum(d*2**(n-j) for j,d in enumerate(digits,1)),k)
                left=sum(Fraction(2*d,3**j) for j,d in enumerate(digits,1))
                u=2*x-digits[0]
                tail=[int(u*2**j)-2*int(u*2**(j-1)) for j in range(1,n)]
                self.assertEqual(left,Fraction(2*digits[0],3)+sum(
                    Fraction(2*d,3**(j+1)) for j,d in enumerate(tail,1)))
