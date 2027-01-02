"""Exact mixed-integer formulations and relaxation certificates."""
from fractions import Fraction as F
import itertools, math, unittest

class MixedInteger(unittest.TestCase):
    def test_integer_encoding(self):
        for lo,hi in ((-3,3),(0,1),(1,8),(3,3),(5,9),(-10,1)):
            k=(hi-lo).bit_length()
            vals={lo+sum(2**i*b for i,b in enumerate(bits)) for bits in itertools.product((0,1),repeat=k) if sum(2**i*b for i,b in enumerate(bits))<=hi-lo}
            self.assertEqual(vals,set(range(lo,hi+1)))

    def test_binary_logic(self):
        for n in range(1,6):
            for z in itertools.product((0,1),repeat=n):
                w=[v for v in (F(0),F(1,2),F(1)) if all(v<=a for a in z) and v>=sum(z)-n+1]
                v=[v for v in (F(0),F(1,2),F(1)) if all(v>=a for a in z) and v<=sum(z)]
                self.assertEqual(w,[int(all(z))])
                self.assertEqual(v,[int(any(z))])

    def test_big_m_logic_and_strength(self):
        for z,x in itertools.product((0,1),range(11)):
            self.assertEqual(x<=2+8*(1-z),z==0 or x<=2)
        self.assertFalse(10<=2+7)
        self.assertTrue(10<=2+100*F(1,2))
        self.assertFalse(10<=2+8*F(1,2))

    def test_box_constant(self):
        a=(3,-2,1);lo=(-1,-2,0);hi=(2,4,3);b=5
        s=sum(c*(u if c>=0 else l) for c,l,u in zip(a,lo,hi))-b
        M=max(0,s)
        vals=[sum(c*x for c,x in zip(a,pt))-b for pt in itertools.product(*[range(l,u+1) for l,u in zip(lo,hi)])]
        self.assertEqual(s,max(vals));self.assertGreaterEqual(M,max(vals))

    def test_binary_product_hull(self):
        for lo,hi in ((-3,4),(1,5),(-4,-1)):
            for z,t0,t1 in itertools.product((F(0),F(1,3),F(1,2),F(1)),(F(0),F(1,2),F(1)),(F(0),F(1,3),F(1))):
                x0=lo+(hi-lo)*t0;x1=lo+(hi-lo)*t1
                x=(1-z)*x0+z*x1;w=z*x1
                self.assertGreaterEqual(w,max(lo*z,x-hi*(1-z)))
                self.assertLessEqual(w,min(hi*z,x-lo*(1-z)))
                if 0<z<1:
                    self.assertEqual(w/z,x1)
                    self.assertEqual((x-w)/(1-z),x0)
                else:self.assertEqual(w,z*x)

    def test_integrality_gap(self):
        ip=max(sum(q) for q in itertools.product((0,1),repeat=2) if 2*sum(q)<=3)
        lp=max(F(a+b,10) for a,b in itertools.product(range(11),repeat=2) if 2*(a+b)<=30)
        self.assertEqual(ip,1)
        self.assertEqual(lp,F(3,2))
        self.assertEqual(lp-ip,F(1,2))
        self.assertTrue(all(sum(q)<=1 for q in itertools.product((0,1),repeat=2) if 2*sum(q)<=3))

if __name__=="__main__":
    unittest.main()
