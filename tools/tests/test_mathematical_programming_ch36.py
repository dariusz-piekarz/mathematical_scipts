"""Exact branching, finite rank, certificates, and knapsack example."""
from fractions import Fraction as F
import itertools, math, unittest

class BranchBound(unittest.TestCase):
    def test_fractional_partition(self):
        for lo,hi in ((-3,3),(0,1),(0,5),(2,8)):
            for k in range(lo,hi):
                v=F(k)+F(1,3)
                children=[{i for i in range(lo,hi+1) if i<=math.floor(v)},
                          {i for i in range(lo,hi+1) if i>=math.ceil(v)}]
                self.assertFalse(children[0]&children[1])
                self.assertEqual(children[0]|children[1],set(range(lo,hi+1)))
                self.assertTrue(math.floor(v)<v<math.ceil(v))

    def test_finite_rank(self):
        for a,b in itertools.product(range(-3,4),repeat=2):
            if a>=b:continue
            for k in range(a,b):
                self.assertLess(k-a,b-a)
                self.assertLess(b-(k+1),b-a)

    def test_active_lower_bound(self):
        # finite illustrative objective values by leaf.
        leaves=[[9,7],[3,4],[12],[]]
        lower=[5,2,10,math.inf];incumbent=7
        self.assertEqual(min(itertools.chain(*leaves)),3)
        active=[l for l in lower if l<incumbent]
        self.assertLessEqual(min([incumbent]+active),3)

    def test_propagation(self):
        for a1,a2,b in itertools.product((-3,-1,1,2),(-2,1,3),range(-3,6)):
            lo1,hi1,lo2,hi2=-2,4,-1,3
            m=min(a2*lo2,a2*hi2);bound=F(b-m,a1)
            for x1,x2 in itertools.product(range(lo1,hi1+1),range(lo2,hi2+1)):
                if a1*x1+a2*x2<=b:
                    if a1>0:self.assertLessEqual(x1,math.floor(bound))
                    else:self.assertGreaterEqual(x1,math.ceil(bound))

    def test_knapsack_tree(self):
        points=[(x,y) for x,y in itertools.product((0,1),repeat=2) if 3*x+2*y<=4]
        self.assertEqual(max(5*x+3*y for x,y in points),5)
        root=(F(1),F(1,2))
        self.assertEqual(3*root[0]+2*root[1],4)
        self.assertEqual(5*root[0]+3*root[1],F(13,2))
        y1=(F(2,3),F(1))
        self.assertEqual(3*y1[0]+2*y1[1],4)
        self.assertEqual(5*y1[0]+3*y1[1],F(19,3))
        self.assertEqual([p for p in points if p[1]==1],[(0,1)])

    def test_infeasible_without_incumbent(self):
        # Binary x in [1/3,2/3]: preprocess rounded bounds is empty.
        self.assertGreater(math.ceil(F(1,3)),math.floor(F(2,3)))

if __name__=="__main__":
    unittest.main()
