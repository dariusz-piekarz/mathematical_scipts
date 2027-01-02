"""Finite arithmetic checks of formulas, not substitutes for operator proofs."""
import math
import unittest


class SchrodingerChecks(unittest.TestCase):
    def test_coulomb_ground_state_radial_equation(self):
        for Z in (.4,1,3):
            for r in (.05,.8,4):
                f=math.exp(-Z*r/2)
                lap=(Z**2/4-Z/r)*f
                self.assertAlmostEqual(-lap-Z/r*f,-Z**2/4*f)

    def test_coulomb_normalization(self):
        for Z in (.4,1,3):
            self.assertAlmostEqual((Z**3/(8*math.pi))*4*math.pi*2/Z**3,1)

    def test_operator_relative_bound(self):
        for Z in (.4,1,3):
            for e in (.02,.2,.9):
                for a,b in [(1,2),(.2,7),(4,.8)]:
                    self.assertLessEqual(2*Z*math.sqrt(a*b),e*a+Z**2/e*b+1e-12)

    def test_hls_exponents(self):
        for q in (2.1,3,4,8,50):
            p=q/(q-1)
            alpha=1-2/q
            self.assertGreater(p,1)
            self.assertLess(alpha*p,1)
            self.assertAlmostEqual(1/p-alpha,1/q)

    def test_dyadic_retarded_sum(self):
        for p,q in [(1,4),(1.5,3),(1.9,2.1)]:
            delta=1/p-1/q
            self.assertLessEqual(sum(2**(-n*delta) for n in range(1,100)),1/(2**delta-1)+1e-12)

    def test_lens_kernel_scale(self):
        for t in (.03,.2,.6,-.3):
            for d in (1,2,3):
                c=math.cos(2*t); tau=math.tan(2*t)/2
                self.assertAlmostEqual(c**(-d/2)*(4*math.pi*abs(tau))**(-d/2),(2*math.pi*abs(math.sin(2*t)))**(-d/2))

    def test_oscillator_multiplicity(self):
        for n in range(10):
            count=sum(1 for a in range(n+1) for b in range(n+1) if a+b<=n)
            self.assertEqual(count,math.comb(n+2,2))


if __name__ == '__main__':
    unittest.main()
