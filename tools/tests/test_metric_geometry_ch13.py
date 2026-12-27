"""Finite witness checks for CBB(0) comparisons."""
import math
from itertools import product
import unittest,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
SOURCE=next((ROOT/"chapters/pl/metric_geometry").glob("13-*.tex"))

def circle(x,y):
    d=abs(x-y)%24
    return min(d,24-d)

def angle(a,b,c):
    return math.acos(max(-1,min(1,(a*a+b*b-c*c)/(2*a*b))))

class MetricGeometryCh13(unittest.TestCase):
    def test_circle_four_point(self):
        for x,y,z in product(range(1,24),repeat=3):
            edges=(x,y,z)
            total=sum(angle(circle(0,a),circle(0,b),circle(a,b))
                      for a,b in zip(edges,edges[1:]+edges[:1]))
            self.assertLessEqual(total,2*math.pi+1e-10)

    def test_tripod_angles(self):
        for r in (.01,.1,.25,1):
            self.assertAlmostEqual(3*angle(r,r,2*r),3*math.pi)

    def test_circle_vertex_side(self):
        for z,y in product(range(24),range(13)):
            for p in range(y+1):
                if y==0: continue
                t=p/y
                self.assertGreaterEqual(circle(z,p)**2+1e-10,
                   (1-t)*circle(z,0)**2+t*circle(z,y)**2-t*(1-t)*y*y)

    def test_rotation_quotient(self):
        for m,i,j in product(range(1,9),range(16),range(16)):
            x=2*math.pi*i/16;y=2*math.pi*j/16
            period=2*math.pi/m
            theta=abs((x-y+period/2)%period-period/2)
            dist2=1+4-4*math.cos(theta)
            direct=min(5-4*math.cos(x-y+k*period) for k in range(m))
            self.assertAlmostEqual(dist2,direct)

    def test_euclidean_angle_triangle(self):
        for a,b in product([0,.1,.3,.8,1.2],repeat=2):
            if a+b>=math.pi or a==b==0: continue
            r=math.sin(a+b)/(math.sin(a)+math.sin(b))
            U=(math.cos(a),-math.sin(a)); V=(math.cos(b),math.sin(b))
            d1=math.hypot(U[0]-r,U[1]); d2=math.hypot(V[0]-r,V[1])
            self.assertAlmostEqual(d1+d2,2*math.sin((a+b)/2))

    def test_short_hinge_step(self):
        for a in range(1,50):
            for b in range(a,100-a):
                a0,b0=a/100,b/100
                if a0+b0<2/3: continue
                s=(2/3-a0)/3
                self.assertGreater(s,1/18)
                self.assertLess(s,b0)
                self.assertLess(a0+s,2/3)
                self.assertLess(a0+2*s,2/3)
                # In Euclidean space the construction has equality.
                P=(0.,a0); X=(0.,0.); Q=(b0,0.)
                Xp=(s,0.)
                ap=math.hypot(s,a0);bp=b0-s
                qdist=math.hypot(a0,b0)
                new_angle=math.acos(-s/ap)
                model=math.sqrt(ap*ap+bp*bp-2*ap*bp*math.cos(new_angle))
                self.assertAlmostEqual(model,qdist)
                self.assertLessEqual(ap+bp,a0+b0+1e-12)

    def test_almost_minimum_geometric_budget(self):
        for eps in (.04,.1,.2,.4):
            for k in (1,5,50):
                total=sum((1-eps)**i/eps for i in range(k))
                self.assertLess(total+1e-14,1/eps**2)
        self.assertLess(625+2*2,5000)

    def test_positive_interpolation_weights(self):
        for k,b in ((1,1.3),(0,2.),(-1,2.4)):
            def sk(t):
                return math.sin(t) if k==1 else math.sinh(t) if k==-1 else t
            def v(t):
                return math.cos(t-b/2) if k==1 else math.cosh(t-b/2) if k==-1 else 1.
            for j in range(1,20):
                t=b*j/20
                w1=sk(b-t)/sk(b)*v(0)/v(t);w2=sk(t)/sk(b)*v(b)/v(t)
                self.assertGreater(w1,0);self.assertGreater(w2,0)
                self.assertAlmostEqual(w1+w2,1)

    def test_local_hinge_and_ultrapower_limits(self):
        # finite approximate midpoints in Euclidean line, error O(1/n)
        for n in range(1,100):
            z=.5+1/(2*n)
            self.assertLessEqual(abs(z),.5+1/n)
            self.assertLessEqual(abs(1-z),.5+1/n)
        # radii in nested almost-minimum argument
        eps=1e-4;ep=4*math.sqrt(eps)
        self.assertLess(1/ep**2+4,1/(2*eps))
        self.assertGreater(1.5*(1-ep),1)

    def test_no_external_placeholder(self):
        s=SOURCE.read_text()
        for label in ('gmet:thm:cbb-equivalence','gmet:thm:cbb-globalization',
                      'gmet:lem:cbb-gdelta-geodesic','gmet:lem:cbb-extend-radius',
                      'gmet:lem:cbb-short-hinge','gmet:lem:cbb-ultrapower-geodesic'):
            m=re.search(re.escape(r"\label{"+label+"}")+r".*?"+r"\\end\{(?:twierdzenie|lemat)\}\s*"+re.escape(r"\begin{proof}"),s,re.S)
            self.assertIsNotNone(m,label)
        self.assertNotIn('Dowodu globalizacji nie',s)
        self.assertNotIn('odwrotny kierunek\nprzytaczamy',s)

if __name__=='__main__':unittest.main()
