"""Finite witness checks for cone and orbit metrics."""
import math
from itertools import product
import unittest

def dcone(a,b,L):
    r,x=a;s,y=b
    angle=min(math.pi,abs((x-y+L/2)%L-L/2))
    return math.sqrt((r-s)**2+4*r*s*math.sin(angle/2)**2)

class MetricGeometryCh17(unittest.TestCase):
    def test_cone_triangle_inequality(self):
        for L in (1,math.pi,2*math.pi,3*math.pi,7*math.pi):
            points=[(r,L*j/8) for r in (0,.5,2) for j in range(8)]
            for a,b,c in product(points,repeat=3):
                self.assertLessEqual(dcone(a,c,L),dcone(a,b,L)+dcone(b,c,L)+1e-10)
    def test_three_angle_obstruction(self):
        for L in (2*math.pi+.01,3*math.pi,8*math.pi):
            A=min(math.pi,L/3)
            self.assertGreater(3*A,2*math.pi)
            self.assertAlmostEqual(dcone((1,0),(1,L/3),L),2*math.sin(A/2))
    def test_radial_circle_lengths(self):
        for L in (1,2*math.pi,3*math.pi):
            for r in (.5,1,3):
                n=2000
                actual=sum(dcone((r,L*j/n),(r,L*(j+1)/n),L) for j in range(n))
                self.assertLess(abs(actual-r*L),r*L*.00001)
    def test_reflection_quotient(self):
        for u,v,t,s in product((-2,-1,0,1,3),repeat=4):
            actual=min((u-v)**2+(t-s)**2,(u-v)**2+(t+s)**2)
            self.assertEqual(actual,(u-v)**2+(abs(t)-abs(s))**2)

    def test_inadmissible_spherical_interpolation(self):
        # Clipped angles satisfying the large-perimeter condition.
        for theta in (.2, .7, 1.8, 3.0):
            for i,j,n in product(range(21),range(21),range(1,10)):
                a,b=math.pi*i/20,math.pi*j/20
                if a+b+theta < 2*math.pi: continue
                phi=theta*n/10
                rhs=(math.sin(theta-phi)*math.cos(a)+math.sin(phi)*math.cos(b))/math.sin(theta)
                bound=math.cos(min(a+phi,b+theta-phi,math.pi))
                self.assertLessEqual(rhs,bound+1e-12)

    def test_spherical_chord_weights(self):
        for theta,r,s,t in product((.07,.6,1.9,3.0),(.2,1,3),(.4,2,7),(.1,.4,.8)):
            vx=(1-t)*r+t*s*math.cos(theta)
            vy=t*s*math.sin(theta)
            rho=math.hypot(vx,vy)
            phi=math.atan2(vy,vx)
            self.assertAlmostEqual((1-t)*r/rho,math.sin(theta-phi)/math.sin(theta))
            self.assertAlmostEqual(t*s/rho,math.sin(phi)/math.sin(theta))
            D2=r*r+s*s-2*r*s*math.cos(theta)
            self.assertAlmostEqual(rho*rho,(1-t)*r*r+t*s*s-t*(1-t)*D2)

    def test_cone_cat_cbb_quadratic_witnesses(self):
        # Angular circles of length >=2pi satisfy the upper comparison;
        # circles of length <=2pi satisfy the lower comparison.
        for L in (1,3,2*math.pi,7,10):
            for deltheta in (.05,L/5,min(L/2,math.pi),L/2):
                r,s=1.2,.7
                d=min(deltheta,math.pi)
                for t in (.1,.5,.9):
                    if d < math.pi:
                        vx=(1-t)*r+t*s*math.cos(d)
                        vy=t*s*math.sin(d)
                        m=(math.hypot(vx,vy),math.atan2(vy,vx))
                    else:
                        a=(1-t)*r-t*s
                        m=(abs(a),0 if a>=0 else deltheta)
                    for i in range(41):
                        z=(.8,L*i/40)
                        lhs=dcone(z,m,L)**2
                        rhs=(1-t)*dcone(z,(r,0),L)**2+t*dcone(z,(s,deltheta),L)**2-t*(1-t)*dcone((r,0),(s,deltheta),L)**2
                        if L>=2*math.pi: self.assertLessEqual(lhs,rhs+1e-10)
                        if L<=2*math.pi: self.assertGreaterEqual(lhs,rhs-1e-10)

    def test_perimeter_obstruction_interpolation(self):
        for L in (.1,.8,1.9,3.0):
            for i,j in product(range(1,10),repeat=2):
                ap,bp=L*i/10,L*j/10
                if i+j>=10: continue
                t=(ap+L-bp)/2
                rhs=(-math.sin(L-t)*math.cos(ap)-math.sin(t)*math.cos(bp))/math.sin(L)
                self.assertLess(rhs,-1)

    def test_curvature_theorem_full_proof(self):
        from pathlib import Path
        path=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("17-*.tex"))
        source=path.read_text()
        proof=source.split(r"\label{gmet:thm:cone-curvature}",1)[1].split(r"\section{Stożki o zadanym kącie całkowitym}",1)[0]
        self.assertIn(r"\begin{proof}",proof)
        self.assertIn(r"\end{proof}",proof)
        for label in ("gmet:eq:cone-cos-cat1","gmet:eq:cone-cos-cbb1","gmet:thm:cbb-globalization","gmet:lem:cbb-gdelta-geodesic"):
            self.assertIn(label,proof)
        self.assertNotIn("przytaczamy",proof)

if __name__=='__main__':unittest.main()
