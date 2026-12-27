"""Finite formula regressions for semilinear equations, not proof verification."""
import math
import unittest

class SemilinearChecks(unittest.TestCase):
    def test_fujita_threshold(self):
        for d in (1,2,3,7):
            p=1+2/d
            self.assertAlmostEqual(d*(p-1)/2,1)
            self.assertGreater(1/(p-.1/d-1),d/2)
            self.assertLess(1/(p+.1/d-1),d/2)
    def test_supercritical_integrable_decay(self):
        for d,p in ((1,4),(2,3),(3,2)):
            exponent=d*(p-1)/2
            integral=1/(exponent-1)
            self.assertGreater(integral,0)
            self.assertAlmostEqual((1-1e-4**(exponent-1))/(exponent-1),
                                   (1-(1+9999)**(1-exponent))/(exponent-1))
    def test_kaplan_integral(self):
        for mu,y in [(2,3),(1,.5+1),(4,6)]:
            # p=2, exact integral of 1/(s^2-mu*s)
            bound=math.log(y/(y-mu))/mu
            self.assertGreater(bound,0)
    def test_wave_concavity_coefficients(self):
        for p,K,V,N in ((2,1,2,7),(3,4,2,15),(1.2,2,4,6)):
            E=(K+V)/2-N/(p+1)
            self.assertAlmostEqual(2*K-2*V+2*N,(p+3)*K+(p-1)*V-2*(p+1)*E)
            self.assertAlmostEqual(1+(p-1)/4,(p+3)/4)
    def test_heat_negative_energy(self):
        for p in (1.5,2,4):
            N=10
            grad=1.9*N/(p+1)
            self.assertLess(grad/2-N/(p+1),0)
            self.assertGreater(-2*grad+2*N,2*(p-1)*N/(p+1))
    def test_subcritical_bootstrap(self):
        for d,p in ((3,4.9),(5,2.2),(9,1.55),(20,1.21)):
            a=(d-2)/(2*d)
            self.assertLess(a,2/(d*(p-1)))
            for _ in range(1000):
                if p*a<=2/d: break
                a=p*a-2/d
            else: self.fail("bootstrap did not terminate")
    def test_pohozaev_critical(self):
        for d in (3,4,5,9):
            p=(d+2)/(d-2)
            self.assertAlmostEqual((d-2)/2-d/(p+1),0)
            self.assertGreater((d-2)/2-d/(p+2),0)
    def test_high_dim_wave_threshold(self):
        for d in (3,4,5,9):
            p=d/(d-2)
            self.assertAlmostEqual(2*p,2*d/(d-2))
            self.assertLess(p,(d+2)/(d-2))

if __name__=='__main__': unittest.main()
