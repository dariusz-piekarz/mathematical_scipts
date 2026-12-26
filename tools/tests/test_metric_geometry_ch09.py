"""Finite models for CAT comparison and sidepoint monotonicity."""
import math
import unittest
from itertools import product

def side_distance(k,s,t,angle):
    if k==0:return math.sqrt(max(0,s*s+t*t-2*s*t*math.cos(angle)))
    R=1/math.sqrt(abs(k))
    if k>0:return R*math.acos(max(-1,min(1,math.cos(s/R)*math.cos(t/R)+math.sin(s/R)*math.sin(t/R)*math.cos(angle))))
    return R*math.acosh(max(1,math.cosh(s/R)*math.cosh(t/R)-math.sinh(s/R)*math.sinh(t/R)*math.cos(angle)))

class MetricGeometryCh09(unittest.TestCase):
    def test_monotonicity_of_model_sidepoints(self):
        for k,b,c in product((-2,-1,0,1,2),(.2,.6),(.2,.7)):
            prev=-1
            for n in range(31):
                h=side_distance(k,b,c,n*math.pi/30)
                self.assertGreaterEqual(h+1e-12,prev)
                prev=h

    def test_euclidean_full_comparison(self):
        for b,c in ((1.2,.9),(.5,2)):
            for alpha in (.3,1.5,2.9):
                for i,j in product(range(11),repeat=2):
                    s,t=b*i/10,c*j/10
                    self.assertAlmostEqual(math.hypot(s-t*math.cos(alpha),t*math.sin(alpha)),side_distance(0,s,t,alpha))

    def test_l1_short_geodesic_bigon(self):
        for r in (.001,.1,1):
            def gamma(t):return min(t,r),max(0,t-r)
            def eta(t):
                x,y=gamma(t);return y,x
            def dist(x,y):return sum(abs(a-b) for a,b in zip(x,y))
            grid=[2*r*i/20 for i in range(21)]
            for s,t in product(grid,repeat=2):
                self.assertAlmostEqual(dist(gamma(s),gamma(t)),abs(s-t))
                self.assertAlmostEqual(dist(eta(s),eta(t)),abs(s-t))
            self.assertAlmostEqual(dist(gamma(r),eta(r)),2*r)
            self.assertEqual(gamma(0),eta(0))
            self.assertEqual(gamma(2*r),eta(2*r))

    def test_rescaling_models(self):
        for k in (-1,0,1):
            for lam in (.4,2,3):
                d=side_distance(k,.5,.7,1.2)
                self.assertAlmostEqual(side_distance(k/lam**2,lam*.5,lam*.7,1.2),lam*d)

    def test_continuity_for_equal_limit_sides(self):
        for k in (-1,0,1):
            for eps in (.1,.01,.001):
                for i in range(11):
                    t=i/10
                    self.assertLessEqual(side_distance(k,t*.5,t*(.5+eps),eps),2*eps+1e-12)
                self.assertAlmostEqual(side_distance(k,.5,.5,0),0,places=7)

if __name__=='__main__':unittest.main()
