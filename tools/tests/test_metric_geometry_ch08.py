"""Model triangles: exact angular and numerical distance checks."""
import math
import unittest

def cs(k,r):
    if k==0:return 1,r
    R=1/math.sqrt(abs(k))
    return (math.cos(r/R),R*math.sin(r/R)) if k>0 else (math.cosh(r/R),R*math.sinh(r/R))

def opp(k,b,c,alpha):
    if k==0:return math.sqrt(max(0,b*b+c*c-2*b*c*math.cos(alpha)))
    cb,sb=cs(k,b);cc,sc=cs(k,c)
    z=cb*cc+k*sb*sc*math.cos(alpha)
    return math.acos(max(-1,min(1,z)))/math.sqrt(k) if k>0 else math.acosh(max(1,z))/math.sqrt(-k)

def angle(k,a,b,c):
    if k==0:v=(b*b+c*c-a*a)/(2*b*c)
    else:
        ca,_=cs(k,a);cb,sb=cs(k,b);cc,sc=cs(k,c)
        v=(ca-cb*cc)/(k*sb*sc)
    return math.acos(max(-1,min(1,v)))

class MetricGeometryCh08(unittest.TestCase):
    def test_roundtrip(self):
        for k in (-4,-1,-.25,0,.25,1,4):
            for b,c in ((.1,.4),(.4,.6),(.6,.65)):
                for t in (0.1,.5,1.3,2.1,3):
                    a=opp(k,b,c,t)
                    self.assertAlmostEqual(angle(k,a,b,c),t,places=10)

    def test_sphere_perimeter_constraint(self):
        b=c=3*math.pi/4
        self.assertAlmostEqual(opp(1,b,c,math.pi),math.pi/2)
        a=b=c=2*math.pi/3
        self.assertAlmostEqual(angle(1,a,b,c),math.pi,places=7)

    def test_metric_degeneracies(self):
        for k in (-1,0,1):
            self.assertAlmostEqual(opp(k,.7,.5,0),.2)
            self.assertAlmostEqual(opp(k,.7,.5,math.pi),1.2)
            self.assertAlmostEqual(opp(k,0,.7,1),.7)
            self.assertAlmostEqual(opp(k,.7,.7,0),0,places=7)

    def test_equilateral_angle_order(self):
        r=math.pi/3
        self.assertAlmostEqual(math.cos(angle(1,r,r,r)),1/3)
        self.assertAlmostEqual(angle(0,r,r,r),math.pi/3)
        self.assertAlmostEqual(math.cos(angle(-1,r,r,r)),math.cosh(r)/(1+math.cosh(r)))
        self.assertLess(angle(-1,r,r,r),angle(0,r,r,r))
        self.assertLess(angle(0,r,r,r),angle(1,r,r,r))

    def test_sidepoint_and_flat_limit(self):
        for k in (-1,0,1):
            b,c,t=.8,.9,1.2
            a=opp(k,b,c,t)
            h=opp(k,b/2,c/2,angle(k,a,b,c))
            self.assertAlmostEqual(h,opp(k,b/2,c/2,t))
        for k in (-1e-5,1e-5):
            self.assertAlmostEqual(angle(k,1.1,.8,.9),angle(0,1.1,.8,.9),places=5)

if __name__=='__main__':unittest.main()
