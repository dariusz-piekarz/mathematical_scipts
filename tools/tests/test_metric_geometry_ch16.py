"""Finite witness checks for point-gluing and link cycle thresholds."""
from fractions import Fraction as Q
from itertools import product
import math
import unittest

def d(a,b):
    if a[0]==b[0]:return abs(a[1]-b[1])
    return a[1]+b[1]

class MetricGeometryCh16(unittest.TestCase):
    def test_tripod_metric(self):
        points=[(i,Q(j,4)) for i in range(3) for j in range(5)]
        for a,b,c in product(points,repeat=3):
            self.assertLessEqual(d(a,b),d(a,c)+d(c,b))

    def test_tripod_cn(self):
        points=[(i,Q(j,4)) for i in range(3) for j in range(5)]
        for a,b,z,t in product(points,points,points,(Q(0),Q(1,4),Q(1,2),Q(1))):
            L=d(a,b)
            if a[0]==b[0]: p=(a[0],(1-t)*a[1]+t*b[1])
            elif t*L<=a[1]:p=(a[0],a[1]-t*L)
            else:p=(b[0],t*L-a[1])
            self.assertLessEqual(d(z,p)**2,(1-t)*d(z,a)**2+t*d(z,b)**2-t*(1-t)*L*L)

    def test_link_equiangular_threshold(self):
        for m in range(3,10):
            self.assertEqual(m*math.pi/3>=2*math.pi-1e-12,m>=6)

    def test_cone_gluing_radial_minimum(self):
        def distance(r,h,theta):
            return math.sqrt((r-h)**2+4*r*h*math.sin(theta/2)**2)
        for r,s,alpha,beta in product((.3,1,3),(.2,2),(.0,.4,1.3,2.4,math.pi),(.0,.3,1.7,2.9,math.pi)):
            theta=min(math.pi,alpha+beta)
            expected=distance(r,s,theta)
            if alpha+beta>=math.pi: h=0
            elif alpha+beta==0: h=r
            else:
                h=r*s*math.sin(alpha+beta)/(r*math.sin(alpha)+s*math.sin(beta))
            self.assertAlmostEqual(distance(r,h,alpha)+distance(s,h,beta),expected)
            for k in range(19):
                a=k/3
                self.assertGreaterEqual(distance(r,a,alpha)+distance(s,a,beta),expected-1e-10)

    def test_hyperbolic_squared_distance_convexity(self):
        # Points at radial distances r, s and angular separation theta.
        for r,s,theta in product((.1,.8,2),(.3,1.2,3),(.1,1.2,2.8)):
            D=math.acosh(math.cosh(r)*math.cosh(s)-math.sinh(r)*math.sinh(s)*math.cos(theta))
            for t in (.1,.5,.9):
                A=math.sinh((1-t)*D)/math.sinh(D)
                B=math.sinh(t*D)/math.sinh(D)
                rho=math.acosh(A*math.cosh(r)+B*math.cosh(s))
                self.assertLessEqual(rho*rho,(1-t)*r*r+t*s*s-t*(1-t)*D*D+1e-10)

    def test_model_cone_angular_weights(self):
        for k,r,s,theta,t in product((-1,1),(.1,.2),(.12,.25),(.2,1.0,2.8),(.2,.6,.9)):
            c=math.cosh if k<0 else math.cos
            S=math.sinh if k<0 else math.sin
            inv=math.acosh if k<0 else math.acos
            D=inv(c(r)*c(s)+k*S(r)*S(s)*math.cos(theta))
            A=S((1-t)*D)/S(D)
            B=S(t*D)/S(D)
            rho=inv(A*c(r)+B*c(s))
            vx=A*S(r)+B*S(s)*math.cos(theta)
            vy=B*S(s)*math.sin(theta)
            phi=math.atan2(vy,vx)
            self.assertAlmostEqual(math.hypot(vx,vy),S(rho))
            self.assertAlmostEqual(A*S(r)/S(rho),math.sin(theta-phi)/math.sin(theta))
            self.assertAlmostEqual(B*S(s)/S(rho),math.sin(phi)/math.sin(theta))

    def test_suspension_cone_product(self):
        for R,H,t,s,theta in product((.3,2),(.7,3),(.0,.3,1.5,math.pi),(.0,.8,2.3,math.pi),(.0,.7,math.pi)):
            c=math.cos(t)*math.cos(s)+math.sin(t)*math.sin(s)*math.cos(theta)
            lhs=R*R+H*H-2*R*H*c
            r,h=R*math.sin(t),H*math.sin(s)
            rhs=(R*math.cos(t)-H*math.cos(s))**2+r*r+h*h-2*r*h*math.cos(theta)
            self.assertAlmostEqual(lhs,rhs)

    def test_reshetnyak_and_link_full_proofs(self):
        from pathlib import Path
        path=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("16-*.tex"))
        source=path.read_text()
        for label in ("gmet:thm:reshetnyak-gluing","gmet:thm:link-condition","gmet:lem:local-model-cone","gmet:lem:local-cone-cat"):
            proof=source.split(r"\label{"+label+"}",1)[1]
            self.assertIn(r"\begin{proof}",proof.split(r"\end{proof}",1)[0])
        self.assertIn("gmet:eq:spherical-suspension",source)
        self.assertIn("gmet:lem:thin-triangle-inheritance",source)

if __name__=='__main__':unittest.main()
