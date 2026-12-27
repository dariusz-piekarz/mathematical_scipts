"""Finite arithmetic checks on Hamilton-Jacobi formulas and estimates."""
import math
import unittest


class HamiltonJacobiChecks(unittest.TestCase):
    def test_first_characteristic_singularity(self):
        for t in (0,.4,.9):
            self.assertGreater(1-t,0)
        self.assertEqual(1-1,0)
        self.assertLess(1-1.5,0)

    def test_cosine_shock_root(self):
        a=1.495782
        self.assertLess(abs(a-1.5*math.sin(a)),1e-6)
        self.assertGreater(1.5*math.sin(a)**2/2+math.cos(a),-1)

    def test_quadratic_dynamic_programming(self):
        for a,b,x,y in [(1,2,3,-2),(.2,4,0,1.3)]:
            z=y+b/(a+b)*(x-y)
            self.assertAlmostEqual((x-z)**2/(2*a)+(z-y)**2/(2*b),(x-y)**2/(2*(a+b)))

    def test_cole_hopf_affine_data(self):
        # Gaussian moment for g(x)=p*x; exact independent of epsilon.
        for eps in (.05,.2,1):
            for p,t,x in [(1,2,3),(-2,.4,.1)]:
                log_moment=-p*x/(2*eps)+p*p*t/(4*eps)
                self.assertAlmostEqual(-2*eps*log_moment,p*x-t*p*p/2)

    def test_uniform_convex_conjugate(self):
        for mu in (.1,1,7):
            for v,w in [(1,2),(-2,3),(.4,-1)]:
                self.assertAlmostEqual(abs(v/mu-w/mu),abs(v-w)/mu)
                self.assertGreaterEqual((v-w)**2/(2*mu),0)

    def test_infimal_translation_contraction(self):
        g=[math.cos(y/10) for y in range(-50,51)]
        h=[v+.3*math.sin(j) for j,v in enumerate(g)]
        for x,t in ((0,.6),(1,3)):
            G=min(v+(x-y/10)**2/(2*t) for y,v in zip(range(-50,51),g))
            H=min(v+(x-y/10)**2/(2*t) for y,v in zip(range(-50,51),h))
            self.assertLessEqual(abs(G-H),max(abs(v-w) for v,w in zip(g,h)))

    def test_semiconcavity_quadratic_cost(self):
        for t in (.1,1,2):
            for x,y,h in ((0,1,.4),(3,-1,2)):
                L=lambda z:(z-y)**2/(2*t)
                self.assertAlmostEqual(L(x+h)+L(x-h)-2*L(x),h*h/t)


if __name__ == '__main__':
    unittest.main()
