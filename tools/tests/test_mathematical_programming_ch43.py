"""Exact stochastic expectation and variance identities."""
from fractions import Fraction as F
import itertools, unittest

class StochasticGradient(unittest.TestCase):
    def test_sgd_quadratic_descent(self):
        for x,a in itertools.product((F(-2),F(0),F(3)),(F(1,10),F(1,2),F(1))):
            g=x;vals=[(x-a*(g+xi))**2/2 for xi in (-1,1)]
            expected=sum(vals)/2
            bound=x*x/2-a*(1-a/2)*g*g+a*a/2
            self.assertEqual(expected,bound)

    def test_strong_convex_recursion(self):
        for a in (F(1,10),F(1,2),F(1)):
            e=F(4)
            for k in range(1,8):
                e=(1-a)**2*e+a*a
                bound=(1-a)**k*4+a*(1-(1-a)**k)
                self.assertLessEqual(e,bound)

    def test_exact_noise_floor(self):
        for a in (F(1,10),F(1,2),F(3,2)):
            e=F(4)
            for k in range(1,8):
                e=(1-a)**2*e+a*a
                exact=(1-a)**(2*k)*4+a/(2-a)*(1-(1-a)**(2*k))
                self.assertEqual(e,exact)

    def test_minibatch_variance(self):
        for b in range(1,7):
            vals=[F(sum(z),b) for z in itertools.product((-1,1),repeat=b)]
            self.assertEqual(sum(vals)/len(vals),0)
            self.assertEqual(sum(v*v for v in vals)/len(vals),F(1,b))

    def test_svrg(self):
        # fi gradients Li*x with Li=1,2,3, average=2*x.
        for x,snap in itertools.product((F(0),F(1),F(3,2)),repeat=2):
            V=[L*(x-snap)+2*snap for L in (1,2,3)]
            self.assertEqual(sum(V)/3,2*x)
            var=sum((v-2*x)**2 for v in V)/3
            self.assertLessEqual(var,9*(x-snap)**2)

    def test_coordinate_relative_variance(self):
        g=(F(1),F(-2),F(3));n=len(g)
        vals=[tuple(n*g[i] if j==i else F(0) for j in range(n)) for i in range(n)]
        mean=tuple(sum(v[j] for v in vals)/n for j in range(n))
        self.assertEqual(mean,g)
        var=sum(sum((a-b)**2 for a,b in zip(v,g)) for v in vals)/n
        self.assertEqual(var,(n-1)*sum(a*a for a in g))

if __name__=="__main__":
    unittest.main()
