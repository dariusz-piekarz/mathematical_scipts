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

    def test_spherical_diameter_midpoint_inequality(self):
        for a in (1.7,2.1,2.7):
            r=min(.03,(math.pi-a)/4,(a-math.pi/2)/4)
            A=math.cos(a)*math.cos(r);B=math.sin(a)*math.sin(r)
            for theta in (.2,.7,1.3,1.6,2.9):
                self.assertLess(math.acos(A+B*math.cos(theta))+math.acos(A-B*math.cos(theta)),2*a)

    def test_near_rays_model_angles(self):
        for k,b,ratio,phi in product((-1,0,1),(.1,.2),(.05,.25,.5),(.005,.02,.1)):
            a=b*ratio
            if k==1:
                c=math.acos(math.cos(a)*math.cos(b)+math.sin(a)*math.sin(b)*math.cos(phi))
                cosB=(math.sin(a)*math.cos(b)-math.cos(a)*math.sin(b)*math.cos(phi))/math.sin(c)
                sinB=math.sin(b)*math.sin(phi)/math.sin(c)
            elif k==-1:
                c=math.acosh(math.cosh(a)*math.cosh(b)-math.sinh(a)*math.sinh(b)*math.cos(phi))
                cosB=(math.sinh(a)*math.cosh(b)-math.cosh(a)*math.sinh(b)*math.cos(phi))/math.sinh(c)
                sinB=math.sinh(b)*math.sin(phi)/math.sinh(c)
            else:
                c=math.sqrt((a-b)**2+2*a*b*(1-math.cos(phi)))
                cosB=(a-b*math.cos(phi))/c
                sinB=b*math.sin(phi)/c
            self.assertLess(cosB,0)
            self.assertAlmostEqual(cosB*cosB+sinB*sinB,1,places=9)
            self.assertLessEqual(sinB,3*math.sin(phi))

    def test_model_radial_monotonicity(self):
        for k,r,s,a,b in product((-1,0,1),(.15,.7),(.3,.9),(.0,.3,1.4),(1.6,2.2,math.pi)):
            def dist(t):
                if k==1:return math.acos(math.cos(r)*math.cos(s)+math.sin(r)*math.sin(s)*math.cos(t))
                if k==-1:return math.acosh(math.cosh(r)*math.cosh(s)-math.sinh(r)*math.sinh(s)*math.cos(t))
                return math.sqrt((r-s)**2+2*r*s*(1-math.cos(t)))
            self.assertLessEqual(dist(a),dist(b))

    def test_inverse_approximation_squeeze(self):
        # A finite mesh and a nonmeasurability-independent membership witness.
        eps=.06
        X=[j/20 for j in range(21)]
        Xi=[j/50 for j in range(51)]
        f=lambda x:x
        g=lambda y:min(X,key=lambda x:(abs(x-y),x))
        A=[x for x in X if .3<=x<=.7]
        for y in Xi:
            inner=min(abs(g(y)-x) for x in X if x not in A)>5*eps
            in_image=min(abs(y-f(x)) for x in A)<eps
            outer=min(abs(g(y)-x) for x in A)<5*eps
            if inner:self.assertTrue(in_image)
            if in_image:self.assertTrue(outer)

    def test_volume_and_singular_full_proofs(self):
        from pathlib import Path
        source=next((Path(__file__).resolve().parents[2]/"chapters/pl/metric_geometry").glob("26-*.tex")).read_text()
        for label in ("gmet:thm:alexandrov-singular-dimension","gmet:thm:alexandrov-volume-comparison","gmet:thm:alexandrov-volume-convergence","gmet:lem:alexandrov-model-noncontracting","gmet:lem:alexandrov-positive-diameter"):
            text=source.split(r"\label{"+label+"}",1)[1]
            self.assertIn(r"\begin{proof}",text.split(r"\end{proof}",1)[0])
        self.assertIn("gmet:eq:alexandrov-chart-measure-limit",source)

if __name__=='__main__':unittest.main()
