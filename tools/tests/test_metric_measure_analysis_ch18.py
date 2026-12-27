"""Finite witness checks of the variation algebra and approximation examples."""
import unittest
from fractions import Fraction as Q
from itertools import product
def variation(v):
    return sum(abs(x-y) for x,y in zip(v,v[1:]))
class AMM18(unittest.TestCase):
    def test_triangle_and_homogeneity(self):
        for a,b in product(product(range(-1,2),repeat=4),repeat=2):
            self.assertLessEqual(variation(tuple(x+y for x,y in zip(a,b))),variation(a)+variation(b))
            self.assertEqual(variation(tuple(-2*x for x in a)),2*variation(a))
    def test_disjoint_intervals(self):
        for v in product(range(3),repeat=5):
            self.assertGreaterEqual(variation(v),variation(v[:2])+variation(v[2:]))
    def test_ramp_step_variation(self):
        for n in range(1,16):
            vals=[max(0,min(1,Q(x+n,2*n))) for x in range(-2*n,2*n+1)]
            self.assertEqual(variation(vals),1)
    def test_product_increment(self):
        for a,b,c,d in product((Q(0),Q(1,3),Q(1)),repeat=4):
            self.assertLessEqual(abs(a*b-c*d),abs(a)*abs(b-d)+abs(d)*abs(a-c))
    def test_colored_annuli(self):
        # Exhaustion of the line by integer radii, shell (i-2,i+2)
        # has overlap at most four, and has no same-color overlap.
        for r in (Q(k,4) for k in range(1,100)):
            indices=[i for i in range(4,30) if i-2<r<i+2]
            self.assertLessEqual(len(indices),4)
            self.assertEqual(len(indices),len({i%4 for i in indices}))
    def test_partition_of_unity(self):
        def theta(i,x): return max(Q(0),min(Q(1),Q(i+1)-abs(x)))
        for x in (Q(k,4) for k in range(-80,81)):
            m=3;weights=[theta(m,x)]+[theta(i,x)-theta(i-1,x) for i in range(m+1,25)]
            self.assertEqual(sum(weights),1)
            self.assertTrue(all(w>=0 for w in weights))
    def test_tail_variation_budget(self):
        weights=[Q(1,2**i) for i in range(1,31)]
        for m in range(3,24):
            tail=sum(weights[m-2:]);shells=[set(range(i-2,min(30,i+2))) for i in range(m+1,29)]
            total=sum(sum(weights[j] for j in c) for c in shells)
            self.assertLessEqual(total,4*tail)
if __name__ == '__main__': unittest.main()
