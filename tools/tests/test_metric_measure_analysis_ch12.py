"""Finite witness checks for metric speed and differentiating in coordinates."""
import unittest
from itertools import product
from fractions import Fraction as Q
class AMM12(unittest.TestCase):
    def test_distance_coordinates(self):
        points=list(product(range(-3,4),repeat=2))
        d=lambda x,y:sum(abs(a-b) for a,b in zip(x,y))
        for x,y in product(points,repeat=2):
            self.assertEqual(d(x,y),max(abs(d(x,z)-d(y,z)) for z in points))
    def test_backtracking_speed(self):
        # gamma(t)=|t|, the interval straddles the turning point.
        for a,b in [(Q(-2),Q(3)),(Q(-3),Q(-1)),(Q(1),Q(4))]:
            cuts=[a]+([Q(0)] if a<0<b else [])+[b]
            self.assertEqual(sum(abs(abs(v)-abs(u)) for u,v in zip(cuts,cuts[1:])),b-a)
    def test_metric_differential_semidefinite(self):
        for x,y in product(range(-10,11),repeat=2):
            self.assertEqual(abs(x),abs(-x))
            self.assertLessEqual(abs(x+y),abs(x)+abs(y))
            self.assertEqual(abs(3*x),3*abs(x))
    def test_product_remainder(self):
        for h in (Q(1,2),Q(-1,4),Q(1,8),Q(-1,16)):
            x=Q(3,2); f=lambda z:2*z+1; g=lambda z:3*z-2
            rem=f(x+h)*g(x+h)-f(x)*g(x)-(2*g(x)+3*f(x))*h
            self.assertEqual(rem,6*h*h)
    def test_seminorm_supremum_of_distance_derivatives(self):
        # A family of linear functionals, representative of differentiable
        # scalar distance coordinates, induces a seminorm by a supremum.
        rows=((1,2),(-2,1),(1,0)); S=lambda v:max(abs(sum(a*b for a,b in zip(w,v))) for w in rows)
        V=list(product(range(-2,3), repeat=2))
        for v,w in product(V,repeat=2):
            self.assertLessEqual(S(tuple(a+b for a,b in zip(v,w))),S(v)+S(w))
            self.assertEqual(S(tuple(-2*a for a in v)),2*S(v))
    def test_dual_net_bound(self):
        # Finite net of Euclidean unit circle norms a linear functional.
        import math
        S=[(math.cos(j*2*math.pi/32),math.sin(j*2*math.pi/32)) for j in range(32)]
        for u in product(range(-4,5),repeat=2):
            h=math.hypot(*u);m=max(abs(a*u[0]+b*u[1]) for a,b in S)
            self.assertLessEqual(.75*h,m+1e-12)
    def test_dimension_net_constants(self):
        for K in (1,2,5,20):
            H=8*K;beta=1/(16*K*H)
            self.assertLessEqual(beta,1)
            self.assertLessEqual(H*beta+1/(16*K),1/(8*K)+1e-12)
            self.assertLess(1/(8*K),1/(4*K))
    def test_chart_coefficients_unique(self):
        # Rational approximants of a coefficient vector are controlled by
        # a nondegenerate norm, here Euclidean l1.
        target=(Q(1,3),Q(-2,5))
        for m in (3,5,7,11,101):
            a=tuple(Q(round(x*m),m) for x in target)
            self.assertLessEqual(sum(abs(x-y) for x,y in zip(a,target)),Q(1,m))
if __name__=='__main__':unittest.main()
