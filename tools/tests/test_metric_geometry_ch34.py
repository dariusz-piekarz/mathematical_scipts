"""Finite regression witnesses for boundary gluing, not proof verification."""
import math
import unittest
from itertools import product
from pathlib import Path


def sc(k, x):
    if k == 0:
        return x, 1.0
    z = math.sqrt(abs(k))
    return ((math.sin(z*x)/z, math.cos(z*x)) if k > 0 else
            (math.sinh(z*x)/z, math.cosh(z*x)))


def m(k, x):
    return x*x/2 if k == 0 else (1-sc(k,x)[1])/k


class MetricGeometryCh34(unittest.TestCase):
    def test_curvature_model_addition_and_second_order(self):
        for k,a,b in product((-2,-1,0,1,2),(.1,.2),(.15,.3)):
            sa,ca=sc(k,a); sb,cb=sc(k,b); sd,cd=sc(k,a+b)
            self.assertAlmostEqual(sa,sd*cb-cd*sb)
            for delta in (.05,.3,.8):
                val=m(k,a+b)-sa*sb*(1-math.cos(delta))
                if k == 0:
                    exact=(a*a+b*b+2*a*b*math.cos(delta))/2
                else:
                    exact=(1-ca*cb+k*sa*sb*math.cos(delta))/k
                    # actual angle is pi-delta: c(D)=ca*cb-k*sa*sb*cos(delta)
                self.assertAlmostEqual(val,exact)
            for angle in (.2,.9,1.4,2.4):
                second=(sd*cb-sa)/sb*math.sin(angle)**2+cd*math.cos(angle)**2
                self.assertAlmostEqual(second,cd)

    def test_model_crossing_positive_ray(self):
        for a,b,beta,delta in product((.1,.5),(.2,.7),(.4,1.2,2.7),(.01,.1)):
            bj=beta-delta
            x=a*b*math.sin(delta)/(a*math.sin(beta)+b*math.sin(bj))
            self.assertGreaterEqual(x,0)
            u=a*math.sin(beta)/(a*math.sin(beta)+b*math.sin(bj))
            self.assertAlmostEqual((1-u)*a*math.sin(beta)-u*b*math.sin(bj),0)
            self.assertAlmostEqual((1-u)*(-a*math.cos(beta))+u*b*math.cos(bj),x)

    def test_summable_noncompact_gluing(self):
        for t,c in product((.4,1.2),(0.1,.6,1.8)):
            def left(s): return -s
            def right(s): return s-1
            for j in range(10):
                u=t+2*j*c
                self.assertAlmostEqual(right(1+u+c),u+c)
                self.assertAlmostEqual(left(-(u+c)-c),u+2*c)
            partial=sum(math.exp(-t-2*j*c)+math.exp(-t-(2*j+1)*c) for j in range(200))
            self.assertAlmostEqual(partial,math.exp(-t)/(1-math.exp(-c)),places=12)

    def test_radius_pair_in_cone(self):
        for a,b,theta in product((0,.3,1),(.1,2),(0,.2,math.pi)):
            d=math.sqrt(max(0,a*a+b*b-2*a*b*math.cos(theta)))
            self.assertGreaterEqual(d+1e-12,abs(a-b))

    def test_formal_proofs(self):
        root=Path(__file__).resolve().parents[2]/'chapters/pl/metric_geometry'
        src=next(root.glob('34-*.tex')).read_text()
        for label in ('gmet:lem:petrunin-local-quotient','gmet:lem:petrunin-radial-no-shortcut','gmet:lem:petrunin-glued-tangent-upper','gmet:lem:petrunin-glued-tangent-identity','gmet:lem:petrunin-opposite-seam','gmet:lem:petrunin-predistance-ode','gmet:thm:petrunin-gluing-complete-metric'):
            self.assertIn(r'\begin{proof}',src.split(r'\label{'+label+'}',1)[1].split(r'\end{proof}',1)[0])
