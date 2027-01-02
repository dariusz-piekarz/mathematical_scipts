"""Finite arithmetic checks: evolution, time variation and parabolic scaling."""
import math
import unittest


def evolution(t, s):
    # Scalar equation y'+(1+t)y=0.
    return math.exp(-(t-s)-(t*t-s*s)/2)


class ParabolicChecks(unittest.TestCase):
    def test_evolution_composition(self):
        for s, r, t in [(0,.3,1), (.4,.4,2), (.5,1.2,3)]:
            self.assertAlmostEqual(evolution(t, r)*evolution(r, s), evolution(t, s))
            self.assertLessEqual(evolution(t, s), math.exp(-(t-s)))

    def test_time_varying_energy_derivative(self):
        for t in (0,.2,1.4,2):
            a = 1+t
            u = evolution(t, 0)
            du = -a*u
            h = 1e-5
            E = lambda s: (1+s)*evolution(s, 0)**2
            self.assertAlmostEqual((E(t+h)-E(t-h))/(2*h), u*u+2*a*u*du, places=7)

    def test_parabolic_scaling(self):
        for d in range(1,8):
            delta = 2/(d+2)
            for R in (.01,.3,1,7):
                self.assertAlmostEqual(R**(-2)*R**((d+2)*delta), 1)

    def test_iteration_threshold(self):
        for d in range(1,8):
            C,b,delta = 3, 5, 2/(d+2)
            z = C**(-1/delta)*b**(-1/delta**2)
            for j in range(8):
                target = C**(-1/delta)*b**(-1/delta**2-(j+1)/delta)
                z = C*b**j*z**(1+delta)
                self.assertTrue(math.isclose(z,target,rel_tol=1e-9))

    def test_piecewise_time_average_affine(self):
        # On [a,a+h], the L2 approximation error of t by its mean is h^3/12.
        for n in (1,2,4,8):
            h=1/n
            total=sum(h**3/12 for _ in range(n))
            self.assertAlmostEqual(total, h*h/12)

    def test_backward_euler(self):
        for mu in (.1,1,50):
            for tau in (.01,.5,20):
                self.assertLessEqual(1/(1+tau*mu), 1)


if __name__ == '__main__':
    unittest.main()
