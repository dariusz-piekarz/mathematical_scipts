"""Cone representations and certificates for QCQP and SOCP."""
from fractions import Fraction as F
import itertools, math, unittest

class SecondOrderCone(unittest.TestCase):
    def test_rotated_isometry(self):
        for u,v,z in itertools.product(range(-5,6),repeat=3):
            rotated=u>=0 and v>=0 and 2*u*v>=z*z
            # squared Lorentz inequality plus sign of first coordinate
            lorentz=u+v>=0 and (u+v)**2 >= (u-v)**2+2*z*z
            self.assertEqual(rotated,lorentz)

    def test_quadratic_epigraph(self):
        for x,y,t in itertools.product(range(-5,6),repeat=3):
            q=F(x*x+4*y*y,2)+2*x-y+1
            r=t-2*x+y-1
            self.assertEqual(q<=t,r>=0 and 2*r>=x*x+4*y*y)

    def test_ellipse_certificate(self):
        x1=6/math.sqrt(5);x2=3/(2*math.sqrt(5))
        self.assertAlmostEqual(x1*x1+4*x2*x2,9)
        self.assertAlmostEqual(x1+x2,3*math.sqrt(5)/2)

    def test_robust_norm(self):
        for x,y in itertools.product(range(-6,7),repeat=2):
            v=(2*x,y)
            norm=math.hypot(*v)
            if norm:
                u=tuple(z/norm for z in v)
                self.assertAlmostEqual(sum(a*b for a,b in zip(u,v)),norm)
                self.assertAlmostEqual(math.hypot(*u),1)
            else:
                self.assertEqual(norm,0)
            box=abs(v[0])+abs(v[1])
            self.assertEqual(box,max(a*v[0]+b*v[1] for a,b in itertools.product((-1,1),repeat=2)))

    def test_minimax_dual(self):
        a=(0,0);b=(6,8);d=(F(3,5),F(4,5))
        midpoint=(3,4);t=5
        self.assertEqual(sum((x-y)**2 for x,y in zip(midpoint,a)),t*t)
        self.assertEqual(sum((x-y)**2 for x,y in zip(midpoint,b)),t*t)
        sa=tuple(-v/2 for v in d);sb=tuple(v/2 for v in d)
        self.assertEqual(sum(s*s for s in sa),F(1,4))
        self.assertEqual(tuple(x+y for x,y in zip(sa,sb)),(0,0))
        self.assertEqual(sum(x*y for x,y in zip(sa,a))+sum(x*y for x,y in zip(sb,b)),t)
    def test_nonconvex_and_wrong_sign(self):
        self.assertTrue((-1)**2>=1 and 1**2>=1)
        self.assertFalse(0**2>=1)
        self.assertTrue(0**2<=(-1)**2)
        self.assertFalse(abs(0)<=-1)

if __name__=='__main__':
    unittest.main()
