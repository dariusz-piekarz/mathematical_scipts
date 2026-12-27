"""Regression witnesses for regular and singular tangent models."""
import math
import unittest
from itertools import product

class MetricGeometryCh26(unittest.TestCase):
    def test_strainer_euclidean_axes(self):
        for n in range(2, 9):
            axes = [tuple(sign if j == i else 0 for j in range(n))
                    for i in range(n) for sign in (-1, 1)]
            for i, j in product(range(2*n), repeat=2):
                dp = sum(a*b for a,b in zip(axes[i],axes[j]))
                expected = 1 if i == j else -1 if i//2 == j//2 else 0
                self.assertEqual(dp, expected)
    def test_angular_metric_recovery(self):
        for j in range(101):
            angle = math.pi*j/100
            chord = math.sqrt(max(0, 2-2*math.cos(angle)))
            self.assertAlmostEqual(2*math.asin(min(1,chord/2)), angle, places=12)
    def test_flat_cone_scaling_and_singularity(self):
        for m,r,s,t,k in product((2,3,7),(.1,1,3),(.2,2),(0.5,2,7),range(11)):
            length=2*math.pi/m
            theta=length*k/10
            a=min(theta,length-theta)
            d=lambda x,y: math.sqrt(max(0,x*x+y*y-2*x*y*math.cos(a)))
            self.assertAlmostEqual(d(r/t,s/t),d(r,s)/t,places=10)
            self.assertLess(length/2, math.pi)
    def test_rectangular_collapse_volume(self):
        for k in range(1,21):
            width=1/k
            self.assertAlmostEqual(math.hypot(0,width)-0,width)
            # Projection onto the long side distorts distances by at most width.
            for x,y,z in product((0,.25,1), (0,.5,1), (0,width/2,width)):
                self.assertLessEqual(math.hypot(x-y,z)-abs(x-y),width+1e-12)

    def test_strainer_projection_angles(self):
        for phi,psi,theta in product((.25,.7,1.3),(.25,.7,1.3),(.2,.8,1.5)):
            R,S=1/math.cos(phi),1/math.cos(psi)
            T,U=math.tan(phi),math.tan(psi)
            d2=R*R+S*S-2*R*S*math.cos(theta)
            q=(T*T+U*U-d2)/(2*T*U)
            bound=math.cos(theta)+(T-U)**2/(2*T*U)
            self.assertLessEqual(q,bound+1e-12)

    def test_splitting_busemann_pythagoras(self):
        for x,y,z,t in product((-3,0,2),(.1,2),(-2,1),(-7,1,6)):
            initial=(x-z)**2+y*y
            actual=(x+t-z)**2+y*y
            self.assertAlmostEqual(actual,initial+t*t-2*t*(z-x))
            T=1e5
            bp=T-math.hypot(T-x,y)
            bm=T-math.hypot(T+x,y)
            self.assertLessEqual(bp+bm,1e-8)
            self.assertAlmostEqual(bp,x,places=4)
            self.assertAlmostEqual(bm,-x,places=4)

    def test_short_side_expansion_uniform(self):
        for r,theta in product((.7,1.5,2.4),(.0,.4,1.1,2.2,math.pi)):
            for h in (.01,.005,.001):
                for k in (-1,0,1):
                    if k==0: d=math.sqrt(r*r+h*h-2*r*h*math.cos(theta))
                    elif k==1: d=math.acos(math.cos(r)*math.cos(h)+math.sin(r)*math.sin(h)*math.cos(theta))
                    else: d=math.acosh(math.cosh(r)*math.cosh(h)-math.sinh(r)*math.sinh(h)*math.cos(theta))
                    self.assertLessEqual(abs(d-r+h*math.cos(theta)),3*h*h)

    def test_homogeneous_ray_normalization(self):
        for eps in (.001,.02,.1):
            # G diagonal, close to an isometry, then normalize rays.
            for phi,psi in product([i*math.pi/12 for i in range(24)],repeat=2):
                u=(math.cos(phi),math.sin(phi));v=(math.cos(psi),math.sin(psi))
                def normimg(w):
                    a,b=(1-eps)*w[0],(1+eps)*w[1]
                    l=math.hypot(a,b)
                    return a/l,b/l
                a,b=normimg(u),normimg(v)
                d=math.dist(u,v);e=math.dist(a,b)
                self.assertGreaterEqual(e,(1-eps)/(1+eps)*d-1e-12)
                self.assertLessEqual(e,(1+eps)/(1-eps)*d+1e-12)

    def test_spherical_diameter_hypothesis_counterexample(self):
        circumference=4*math.pi
        d=lambda a,b: min(abs(a-b),circumference-abs(a-b))
        pair1=(0,2*math.pi);pair2=(math.pi,3*math.pi)
        self.assertAlmostEqual(d(*pair1),2*math.pi)
        self.assertAlmostEqual(d(*pair2),2*math.pi)
        for a,b in product(pair1,pair2): self.assertAlmostEqual(d(a,b),math.pi)

    def test_new_structural_proofs(self):
        from pathlib import Path
        source=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("26-*.tex")).read_text()
        for label in ("gmet:thm:alexandrov-tangent-structure","gmet:thm:alexandrov-dimension-strainers","gmet:lem:alexandrov-direction-packing","gmet:thm:alexandrov-splitting","gmet:thm:strainer-coordinates"):
            text=source.split(r"\label{"+label+"}",1)[1]
            self.assertIn(r"\begin{proof}",text.split(r"\end{proof}",1)[0])
        self.assertIn("o średnicy co najwyżej $\\pi$ posiada",source)

if __name__=='__main__':unittest.main()
