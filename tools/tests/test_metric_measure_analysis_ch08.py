"""Finite witness checks for Newtonian norm and localization."""
import unittest
from itertools import product
class AMM08(unittest.TestCase):
    def test_p_sum_norm_triangle(self):
        for p,a,b,c,d in product((1,1.5,2,4),(0,1,3),(0,2),(1,4),(0,1)):
            self.assertLessEqual(((a+c)**p+(b+d)**p)**(1/p),(a**p+b**p)**(1/p)+(c**p+d**p)**(1/p)+1e-12)
    def test_sum_tails(self):
        for j in range(1,12):
            self.assertLessEqual(sum(2**(-k) for k in range(j,60)),2**(1-j))
    def test_zero_extension_cutoff(self):
        v=lambda x:max(0,min(1,8*(x-.15),8*(.85-x)))
        for x,y in product((-1,0,.1,.2,.3,.5,.75,.9,1,2),repeat=2):
            self.assertLessEqual(abs(v(x)-v(y)),8*abs(x-y)+1e-12)
        self.assertEqual(v(0),0);self.assertEqual(v(1),0)
if __name__=='__main__':unittest.main()
