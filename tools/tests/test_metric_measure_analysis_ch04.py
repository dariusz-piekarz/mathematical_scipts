"""Finite witness checks for maximal estimates and differentiation."""
import unittest
from itertools import product
class AMM04(unittest.TestCase):
    def test_discrete_weak_and_strong(self):
        # finite uniformly weighted interval metric; a safe doubling constant for balls is 3
        X=list(range(13))
        f=[0,1,3,7,0,2,4,0,1,0,9,1,0]
        M=[max(sum(f[y] for y in X if abs(x-y)<=r)/sum(abs(x-y)<=r for y in X) for r in X) for x in X]
        for t in (.25,1,2,4,8):
            self.assertLessEqual(t*sum(m>t for m in M),27*sum(f))
        for p in (1.5,2,3,4):
            self.assertLessEqual(sum(m**p for m in M),(2**p*p*27/(p-1))*sum(v**p for v in f))
    def test_truncation(self):
        f=[0,1,3,7,0,2,4,0,1,0,9,1,0]
        for t in (1,2,4,8):
            a=[v if v>t/2 else 0 for v in f];b=[v-w for v,w in zip(f,a)]
            self.assertTrue(all(v<=t/2 for v in b))
            for i,j in product(range(len(f)),repeat=2):
                if i<=j:
                    m=sum(f[i:j+1])/(j-i+1)
                    if m>t:self.assertGreater(sum(a[i:j+1])/(j-i+1),t/2)
    def test_discrete_lebesgue_differentiation(self):
        f=[-3,1,0,2,9]
        for i,v in enumerate(f):
            for r in (.1,.5,.9):
                B=[f[j] for j in range(len(f)) if abs(i-j)<r]
                self.assertEqual(sum(abs(w-v) for w in B)/len(B),0)
if __name__=='__main__':unittest.main()
